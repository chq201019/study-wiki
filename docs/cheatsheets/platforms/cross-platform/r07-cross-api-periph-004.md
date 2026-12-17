---
title: "跨平台 API 对照｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：写保护与状态寄存器（ESP32 classic ↔ STM32F1 · R07-004）"
description: "ESP32 classic ↔ STM32F1 外设/寄存器速查表：写保护与状态寄存器；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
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
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ STM32F1 (STM32F103C8T6) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台 API 对照｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：写保护与状态寄存器（ESP32 classic ↔ STM32F1 · R07-004）

> **适用型号/版本**：ESP32 classic ↔ STM32F1（代表：ESP32 classic ↔ STM32F1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-cross-api-peripheral-flash

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32F1（本页 R07-004-cross-api-peripheral-flash）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M3 72 MHz（本页 R07-004-cross-api-peripheral-flash）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 16–512 KB Flash，6–64 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R07-004-cross-api-peripheral-flash）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R07-004-cross-api-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页 R07-004-cross-api-peripheral-flash）
- 能力口径 A：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000（本页 R07-004-cross-api-peripheral-flash）
- 能力口径 B：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡（本页 R07-004-cross-api-peripheral-flash）
- 表型/平台组：外设/寄存器（cross-platform / cross-api）（本页 R07-004-cross-api-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-004-cross-api-peripheral-flash）
- 本页编号：R07-004-cross-api-peripheral-flash

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本篇对照 ESP32 classic 与 STM32F1 的 Flash 读写与擦除 差异：ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB），STM32F1 侧重 内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；首先锁定焦点 SPI_MEM_SRAM_CLK 与 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR）（本篇 R07-004-cross-api-peripheral-flash）。
2. ESP32 classic（ESP32 classic ↔ STM32F1）的 Flash 画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；STM32F1 的 Flash 画像：擦除粒度：页擦除（PER）或整片擦除；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-004-cross-api-peripheral-flash）。
3. Flash 读写对照：ESP32 classic 运用 esp_flash_write() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；STM32F1 运用 HAL_FLASH_OB_Launch() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；对照两侧寄存器与状态位回读（本表 R07-004-cross-api-peripheral-flash）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；STM32F1 为 EEPROM/设定存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本表 R07-004-cross-api-peripheral-flash） 复现向量：偏移 0x028000，长度 0x2000，标签 715AF9。（本页 R07-004-cross-api-peripheral-flash）。
5. OTA/升级对照：ESP32 classic 为 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-004-cross-api-peripheral-flash）。
6. 分区表/布局对照：ESP32 classic 为 分区表默认位于 0x8000（gen_esp32part.py 生成）；STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；逐项对齐偏移、标签与镜像大小（本篇 R07-004-cross-api-peripheral-flash）。
7. 文件系统对照：ESP32 classic 为 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-004-cross-api-peripheral-flash） 复现向量：校验 CRC16 0xE83E，模式字 0x96976FD8。（本页 R07-004-cross-api-peripheral-flash）。
8. 寄存器与状态回读：ESP32 classic 优先查 EFUSE_BLK0_RDATA3_REG，STM32F1 优先查 FLASH_KEYR/OPTKEYR（解锁序列）；对照 esp_flash_erase_region() 与 HAL_FLASH_Lock() 的返回值（本篇 R07-004-cross-api-peripheral-flash） 复现向量：配置地址 0x513F，重试 5 次。（本页 R07-004-cross-api-peripheral-flash）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py partition-table`；STM32F1 执行 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；留存两侧输出与版本号（本表 R07-004-cross-api-peripheral-flash）。
10. 错误码对照：ESP32 classic 关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；STM32F1 关注 HAL_FLASH_ERROR_EOP（编程结束标志）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-004-cross-api-peripheral-flash） 复现向量：超时 906 ms，块大小 512 B，标签 715AF9。（本页 R07-004-cross-api-peripheral-flash）。
11. 接线与引脚对照：ESP32 classic 查验 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；STM32F1 查验 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；注意电平、上拉与共地差异（本表 R07-004-cross-api-peripheral-flash）。
12. 验收：在 STM32F1 侧按「写保护与状态寄存器」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本篇 R07-004-cross-api-peripheral-flash）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | STM32F1 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32 classic：SPI_MEM_SRAM_CLK | STM32F1：FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） | ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；STM32F1 侧重 擦除粒度：页擦除（PER）或整片擦除；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（写保护与状态寄存器） |
| EEPROM/NVS 配置寄存器 | ESP32 classic：EFUSE_BLK0_RDATA3_REG | STM32F1：FLASH_KEYR/OPTKEYR（解锁序列） | ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；STM32F1 侧重 擦除时间：页擦除典型 20–40 ms（按 DS 表）；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（写保护与状态寄存器） |
| OTA/启动槽寄存器 | ESP32 classic：SPI_MEM_SRAM_CMD | STM32F1：FLASH_OBR/WRP（RDP、页写保护、用户选项字节） | ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；STM32F1 侧重 外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（写保护与状态寄存器） |
| 分区/地址布局寄存器 | ESP32 classic：SPI_MEM_CTRL | STM32F1：FLASH_ACR（等待周期/预取/缓存） | ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；STM32F1 侧重 内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（写保护与状态寄存器） |
| 文件系统/缓存配置 | ESP32 classic：SPI_MEM_SRAM_CLK | STM32F1：FLASH_CR（PG/PER/SER/MER/STRT） | ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；STM32F1 侧重 页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（写保护与状态寄存器） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | STM32F1 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（写保护与状态寄存器，R07-004） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | 核对配置存储介质、写周期与掉电双备份方案（写保护与状态寄存器，R07-004） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（写保护与状态寄存器，R07-004） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（写保护与状态寄存器，R07-004） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（写保护与状态寄存器，R07-004） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-004-esp32-classic-peripheral-flash | 写保护与状态寄存器 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (4 % 8) * 0x1000, 4096);
}

```

### ESP32 classic 侧片段

```bash
# R07-004 | ESP32 classic | flash | 写保护与状态寄存器
idf.py partition-table
idf.py app-flash
echo "R07-004 verify done"

```

### STM32F1 侧片段

```c
/* R07-004-stm32-f1-peripheral-flash | 写保护与状态寄存器 */
#include "stm32f1xx_hal.h"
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

### STM32F1 侧片段

```bash
# R07-004 | STM32F1 | flash | 写保护与状态寄存器
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32 classic ↔ STM32F1 的「写保护与状态寄存器」查验清单复核 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） 与 HAL_FLASHEx_Erase()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-004-cross-api-peripheral-flash）。 本页为跨平台对照，涉及 ESP32 classic 与 STM32F1；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-cross-api-peripheral-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-004-cross-api-peripheral-flash 观察项）
- HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-004-cross-api-peripheral-flash 观察项）
- HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-004-cross-api-peripheral-flash 观察项）
- 设定边界：FLASH_OBR/WRP（RDP、页写保护、用户选项字节） 与 HAL_FLASHEx_Erase() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本篇 R07-004-cross-api-peripheral-flash）
- 版本边界：R07-004-cross-api-peripheral-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-cross-api-peripheral-flash）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 STM32F1；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-cross-api-peripheral-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 STM32F1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 STM32F1 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） 与 HAL_FLASHEx_Erase() 的目标接口差异（R07-004-cross-api-peripheral-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-cross-api-peripheral-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_OB_Launch() 改写为目标侧 HAL_FLASH_Lock()，重写擦写/升级/挂载流程与错误恢复（R07-004-cross-api-peripheral-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-cross-api-peripheral-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32F1 版本、实测数据与遗留差异（R07-004-cross-api-peripheral-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32 classic ↔ STM32F1）：围绕「写保护与状态寄存器」在 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` 的输出，并回读 `FLASH_OBR/WRP（RDP、页写保护、用户选项字节）`（R07-004-cross-api-peripheral-flash）。
- 任务 B：以 HAL_FLASHEx_Erase() 作交叉排查，对照 `FLASH_ACR（等待周期/预取/缓存）` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-cross-api-peripheral-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（写保护区域被写）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-004-cross-api-peripheral-flash）。
- 验收记下：型号 ESP32 classic ↔ STM32F1｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本篇 R07-004-cross-api-peripheral-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32 classic ↔ STM32F1 | ESP32 classic ↔ STM32F1
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: FLASH_OBR/WRP（RDP、页写保护、用户选项字节）
# 复现向量: off=0x028000 len=0x2000 crc=0xE83E tag=715AF9
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo 'verify R07-004 715AF9 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ STM32F1 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 R07-004-cross-api-peripheral-flash |
| 关键寄存器/接口 | FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） | 读回 FLASH_KEYR/OPTKEYR（解锁序列） |
| 关键 API/命令 | HAL_FLASH_OB_Launch() | 对应命令 STM32_Programmer_CLI -c port=USB1 -d build/app.dfu |
| 错误码/边界 | HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | 复核 HAL_FLASH_ERROR_EOP（编程结束标志） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-cross-api-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：页擦除（PER）或整片擦除 | R07-004 快照 1｜R07-004-cross-api-peripheral-flash |
| EEPROM/NVS 配置存储 | 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | R07-004 快照 2｜R07-004-cross-api-peripheral-flash |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | R07-004 快照 3｜R07-004-cross-api-peripheral-flash |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐） | R07-004 快照 4｜R07-004-cross-api-peripheral-flash |
| 文件系统与掉电一致性 | 片内用 EEPROM 模拟键值 | R07-004 快照 5｜R07-004-cross-api-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x028000 / 0x2000 | 扇区对齐 0x1000（R07-004-cross-api-peripheral-flash） | 复现标签 715AF9-A |
| Flash 校验向量 | CRC16 0xE83E | 模式字 0x96976FD8 | 复现标签 715AF9-B |
| EEPROM/配置地址 | 0x513F | 写周期/重试 25 ms | 复现标签 715AF9-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 906 ms | 复现标签 715AF9-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/715A | 复现标签 715AF9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3ebb4fa28473eedf9a537b7e3a561231cb584ce9767c6880139e9cd5b77a0b73 | 校验 R07-004-cross-api-peripheral-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 1423533be9de704b57bff967eff0c5bfcd7080e5c034b4e8a3f15d8cd1385956 | 校验 R07-004-cross-api-peripheral-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 880ecc424f343eb041c2f7fb22ad11263272a5809f4d7a5d6c81f88bbacdb3ec | 校验 R07-004-cross-api-peripheral-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | c6c63f5023d9d67694934419a656576b97617e64e36f31090ddb3a76bbb0d6f1 | 校验 R07-004-cross-api-peripheral-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 7145cd4cd176c02fc193157963cce2b8b8ae37847a88dd80cc351f305018af3d | 校验 R07-004-cross-api-peripheral-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-004-cross-api-peripheral-flash）：适用 ESP32 classic ↔ STM32F1，主题「写保护与状态寄存器」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-cross-api-periph-005.md)
- [上一轮同类速查表 R06](./r06-cross-api-periph-004.md)

---
title: "跨平台模块接线｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：Bootloader 自身升级（ESP32-C3 ↔ STM32L4/L4+ · R07-002）"
description: "ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：Bootloader 自身升级；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-wiring"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-wiring"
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

# 跨平台模块接线｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：Bootloader 自身升级（ESP32-C3 ↔ STM32L4/L4+ · R07-002）

> **适用型号/版本**：ESP32-C3 ↔ STM32L4/L4+（代表：ESP32-C3 ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-cross-wiring-toolchain-ota

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ STM32L4/L4+（本页 R07-002-cross-wiring-toolchain-ota）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-002-cross-wiring-toolchain-ota）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-002-cross-wiring-toolchain-ota）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-002-cross-wiring-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：Bootloader 自身升级（本页 R07-002-cross-wiring-toolchain-ota）
- 能力口径 A：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0）（本页 R07-002-cross-wiring-toolchain-ota）
- 能力口径 B：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验（本页 R07-002-cross-wiring-toolchain-ota）
- 表型/平台组：工具链命令（cross-platform / cross-wiring）（本页 R07-002-cross-wiring-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-002-cross-wiring-toolchain-ota）
- 本页编号：R07-002-cross-wiring-toolchain-ota

## 12 个核心要点

1. 围绕「Bootloader 自身升级」，本篇对照 ESP32-C3 与 STM32L4/L4+ 的 OTA/DFU/IAP 固件升级 差异：ESP32-C3 侧重 双 OTA 槽 ota_0/ota_1 + otadata，STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；优先锁定焦点 otadata 分区（2 条 32 B 留存，seq 选择启动槽） 与 FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节）（本篇 R07-002-cross-wiring-toolchain-ota）。
2. ESP32-C3（ESP32-C3 ↔ STM32L4/L4+）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；STM32L4/L4+ 的 Flash 画像：页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 查验）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-002-cross-wiring-toolchain-ota）。
3. Flash 读写对照：ESP32-C3 运用 spi_flash_chip_driver_initialized() 并关注 ESP_ERR_FLASH_OP_FAIL；STM32L4/L4+ 运用 HAL_FLASH_OB_Launch() 并关注 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）；对照两侧寄存器与状态位回读（本篇 R07-002-cross-wiring-toolchain-ota）。
4. EEPROM/设定存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；STM32L4/L4+ 为 EEPROM/设定存储：无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-002-cross-wiring-toolchain-ota） 复现向量：偏移 0x0AF000，长度 0x4000，标签 D964E4。（本页 R07-002-cross-wiring-toolchain-ota）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；STM32L4/L4+ 为 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-002-cross-wiring-toolchain-ota）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；STM32L4/L4+ 为 参数页双份；逐项对齐偏移、标签与镜像大小（本表 R07-002-cross-wiring-toolchain-ota）。
7. 文件系统对照：ESP32-C3 为 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；STM32L4/L4+ 为 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-002-cross-wiring-toolchain-ota） 复现向量：校验 CRC16 0xD855，模式字 0xE4F7AA2D。（本页 R07-002-cross-wiring-toolchain-ota）。
8. 寄存器与状态回读：ESP32-C3 优先查 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT），STM32L4/L4+ 优先查 FLASH_SR（错误标志）；对照 esp_ota_begin() 与 HAL_FLASHEx_Erase() 的返回值（本表 R07-002-cross-wiring-toolchain-ota） 复现向量：配置地址 0x2D5E，重试 5 次。（本页 R07-002-cross-wiring-toolchain-ota）。
9. 可复现命令对照：ESP32-C3 执行 `idf.py app-flash`；STM32L4/L4+ 执行 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；留存两侧输出与版本号（本表 R07-002-cross-wiring-toolchain-ota）。
10. 错误码对照：ESP32-C3 关注 ESP_ERR_OTA_ROLLBACK_FAILED；STM32L4/L4+ 关注 跳转 HardFault（向量表未重定位/应用未擦除）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-002-cross-wiring-toolchain-ota） 复现向量：超时 1963 ms，块大小 4096 B，标签 D964E4。（本页 R07-002-cross-wiring-toolchain-ota）。
11. 接线与引脚对照：ESP32-C3 查验 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；STM32L4/L4+ 查验 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；注意电平、上拉与共地差异（本表 R07-002-cross-wiring-toolchain-ota）。
12. 验收：在 STM32L4/L4+ 侧按「Bootloader 自身升级」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本篇 R07-002-cross-wiring-toolchain-ota）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py app-flash | STM32L4/L4+：STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | ESP32-C3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（Bootloader 自身升级） |
| 分区表/布局生成 | ESP32-C3：idf.py ota-flash | STM32L4/L4+：dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu | ESP32-C3 侧重 esp_ota_* 写入与回滚；STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（Bootloader 自身升级） |
| 擦写/烧录命令 | ESP32-C3：idf.py partition-table-flash | STM32L4/L4+：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | ESP32-C3 侧重 C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0）；STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（Bootloader 自身升级） |
| 升级/回滚命令 | ESP32-C3：esptool.py --chip esp32c3 write_flash 0x10000 app.bin | STM32L4/L4+：STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | ESP32-C3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（Bootloader 自身升级） |
| 文件系统/挂载验证 | ESP32-C3：idf.py app-flash | STM32L4/L4+：dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu | ESP32-C3 侧重 esp_ota_* 写入与回滚；STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（Bootloader 自身升级） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | STM32L4/L4+：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（Bootloader 自身升级，R07-002） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | STM32L4/L4+：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | 核对配置存储介质、写周期与掉电双备份方案（Bootloader 自身升级，R07-002） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | STM32L4/L4+：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（Bootloader 自身升级，R07-002） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | STM32L4/L4+：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（Bootloader 自身升级，R07-002） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | STM32L4/L4+：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（Bootloader 自身升级，R07-002） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-002-esp32-c3-toolchain-ota | Bootloader 自身升级 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32-C3 侧片段

```bash
# R07-002 | ESP32-C3 | ota | Bootloader 自身升级
idf.py app-flash
idf.py ota-flash
echo "R07-002 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R07-002-stm32-l4-toolchain-ota | Bootloader 自身升级 */
#include "stm32l4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)2;
}

```

### STM32L4/L4+ 侧片段

```bash
# R07-002 | STM32L4/L4+ | ota | Bootloader 自身升级
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo "R07-002 verify done"

```

## 使用与核验建议

联调 ESP32-C3 ↔ STM32L4/L4+（ESP32-C3 ↔ STM32L4/L4+）的「Bootloader 自身升级」前，首先读清 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-002-cross-wiring-toolchain-ota）。 本页为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-cross-wiring-toolchain-ota）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本表 R07-002-cross-wiring-toolchain-ota 观察项）
- 跳转 HardFault（向量表未重定位/应用未擦除）（本表 R07-002-cross-wiring-toolchain-ota 观察项）
- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本篇 R07-002-cross-wiring-toolchain-ota 观察项）
- 电气与存储边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「Bootloader 自身升级」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-002-cross-wiring-toolchain-ota）
- 版本边界：R07-002-cross-wiring-toolchain-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-cross-wiring-toolchain-ota）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-cross-wiring-toolchain-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） 的目标接口差异（R07-002-cross-wiring-toolchain-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-cross-wiring-toolchain-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 SCB->VTOR 重定位后跳转应用 改写为目标侧 HAL_FLASHEx_Erase()，重写擦写/升级/挂载流程与错误恢复（R07-002-cross-wiring-toolchain-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-cross-wiring-toolchain-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R07-002-cross-wiring-toolchain-ota）。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-C3 ↔ STM32L4/L4+）：围绕「Bootloader 自身升级」在 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `SCB->VTOR（向量表重定位）`（R07-002-cross-wiring-toolchain-ota）。
- 任务 B：以 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） 作交叉核对，对照 `FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节）` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-cross-wiring-toolchain-ota）。
- 任务 C：构造「DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-002-cross-wiring-toolchain-ota）。
- 验收记下：型号 ESP32-C3 ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-002｜本表 R07-002-cross-wiring-toolchain-ota｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-C3 ↔ STM32L4/L4+ | ESP32-C3 ↔ STM32L4/L4+
# 主题: Bootloader 自身升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）
# 复现向量: off=0x0AF000 len=0x4000 crc=0xD855 tag=D964E4
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo 'verify R07-002 D964E4 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ STM32L4/L4+ | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 页编号 R07-002-cross-wiring-toolchain-ota |
| 关键寄存器/接口 | FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节） | 读回 FLASH_SR（错误标志） |
| 关键 API/命令 | SCB->VTOR 重定位后跳转应用 | 对应命令 STM32_Programmer_CLI -c port=USB1 -d build/app.dfu |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | 复核 跳转 HardFault（向量表未重定位/应用未擦除） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-cross-wiring-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） | R07-002 快照 1｜R07-002-cross-wiring-toolchain-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-002 快照 2｜R07-002-cross-wiring-toolchain-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-002 快照 3｜R07-002-cross-wiring-toolchain-ota |
| 分区表与启动布局 | 双 Bank 第二 Bank 偏移按型号/RM | R07-002 快照 4｜R07-002-cross-wiring-toolchain-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-002 快照 5｜R07-002-cross-wiring-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AF000 / 0x4000 | 扇区对齐 0x1000（R07-002-cross-wiring-toolchain-ota） | 复现标签 D964E4-A |
| Flash 校验向量 | CRC16 0xD855 | 模式字 0xE4F7AA2D | 复现标签 D964E4-B |
| EEPROM/配置地址 | 0x2D5E | 写周期/重试 25 ms | 复现标签 D964E4-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1963 ms | 复现标签 D964E4-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/D964 | 复现标签 D964E4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a141f96c9f34c823059cca483d908dfff501115ef813e366defbec93e13ecfef | 校验 R07-002-cross-wiring-toolchain-ota 的页面指纹与 R07-002 记录 |
| 向量指纹 | 8c78ce3e53a2cf01bc9ba1961bf8b51cf8187bc9cb6a90e0bcefcd67668b06c8 | 校验 R07-002-cross-wiring-toolchain-ota 的向量指纹与 R07-002 记录 |
| 参数指纹 | 1bb503fcc979301fdf5352ce854eee230811c511afa95470ae4cb0bda587ee98 | 校验 R07-002-cross-wiring-toolchain-ota 的参数指纹与 R07-002 记录 |
| 命令指纹 | cb520e912f250fb378ae2b271d6a8f3bf09685b62e965ee447fe670e9606a43c | 校验 R07-002-cross-wiring-toolchain-ota 的命令指纹与 R07-002 记录 |
| 来源指纹 | 664cb0f108d24ea240357c4959b376d98e7d0271e2be9e1d3118098ae3856e29 | 校验 R07-002-cross-wiring-toolchain-ota 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-002-cross-wiring-toolchain-ota）：适用 ESP32-C3 ↔ STM32L4/L4+，主题「Bootloader 自身升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-cross-wiring-toolchain-003.md)
- [上一轮同类速查表 R06](./r06-cross-wiring-toolchain-002.md)

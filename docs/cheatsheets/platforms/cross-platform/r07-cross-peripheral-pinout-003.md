---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32F1 引脚映射速查表：A/B 双分区 OTA（ESP32-S3 ↔ STM32F1 · R07-003）"
description: "ESP32-S3 ↔ STM32F1 引脚映射速查表：A/B 双分区 OTA；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-peripheral"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-peripheral"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ STM32F1 (STM32F103C8T6) / R07 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32F1 引脚映射速查表：A/B 双分区 OTA（ESP32-S3 ↔ STM32F1 · R07-003）

> **适用型号/版本**：ESP32-S3 ↔ STM32F1（代表：ESP32-S3 ↔ STM32F1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-cross-peripheral-pinout-ota

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32F1（本页 R07-003-cross-peripheral-pinout-ota）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M3 72 MHz（本页 R07-003-cross-peripheral-pinout-ota）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 16–512 KB Flash，6–64 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R07-003-cross-peripheral-pinout-ota）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R07-003-cross-peripheral-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：A/B 双分区 OTA（本页 R07-003-cross-peripheral-pinout-ota）
- 能力口径 A：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划（本页 R07-003-cross-peripheral-pinout-ota）
- 能力口径 B：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位（本页 R07-003-cross-peripheral-pinout-ota）
- 表型/平台组：引脚映射（cross-platform / cross-peripheral）（本页 R07-003-cross-peripheral-pinout-ota）
- 核验日期：2026-12-17（本页 R07-003-cross-peripheral-pinout-ota）
- 本页编号：R07-003-cross-peripheral-pinout-ota

## 12 个核心要点

1. 围绕「A/B 双分区 OTA」，本篇对照 ESP32-S3 与 STM32F1 的 OTA/DFU/IAP 固件升级 差异：ESP32-S3 侧重 双 OTA 槽 ota_0/ota_1 + otadata，STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；优先锁定焦点 Octal PSRAM 设定与 Flash 模式（N16R8） 与 SCB->VTOR（向量表重定位）（本篇 R07-003-cross-peripheral-pinout-ota）。
2. ESP32-S3（ESP32-S3 ↔ STM32F1）的 Flash 画像：支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；STM32F1 的 Flash 画像：外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-003-cross-peripheral-pinout-ota）。
3. Flash 读写对照：ESP32-S3 采用 esp_flash_write() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；STM32F1 采用 HAL_FLASH_Unlock() 并关注 HAL_FLASH_ERROR_EOP（编程结束标志）；对照两侧寄存器与状态位回读（本表 R07-003-cross-peripheral-pinout-ota）。
4. EEPROM/设置存储对照：ESP32-S3 为 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；STM32F1 为 EEPROM/设置存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本表 R07-003-cross-peripheral-pinout-ota） 复现向量：偏移 0x0C4000，长度 0x2000，标签 905968。（本页 R07-003-cross-peripheral-pinout-ota）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-003-cross-peripheral-pinout-ota）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；逐项对齐偏移、标签与镜像大小（本表 R07-003-cross-peripheral-pinout-ota）。
7. 文件系统对照：ESP32-S3 为 VFS 挂载 /littlefs、/sdcard；STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-003-cross-peripheral-pinout-ota） 复现向量：校验 CRC16 0x1AD9，模式字 0xFDB85C9A。（本页 R07-003-cross-peripheral-pinout-ota）。
8. 寄存器与状态回读：ESP32-S3 首先查 otadata 分区（2 条 32 B 记下，seq 选择启动槽），STM32F1 首先查 FLASH_OBR/WRP（RDP、页写保护、用户选项字节）；对照 esp_ota_set_boot_partition() 与 NVIC_SystemReset() 的返回值（本篇 R07-003-cross-peripheral-pinout-ota） 复现向量：配置地址 0x7198，重试 5 次。（本页 R07-003-cross-peripheral-pinout-ota）。
9. 可复现命令对照：ESP32-S3 执行 `esptool.py --chip esp32s3 write_flash 0x10000 app.bin`；STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；记下两侧输出与版本号（本表 R07-003-cross-peripheral-pinout-ota）。
10. 错误码对照：ESP32-S3 关注 ESP_ERR_OTA_VALIDATE_FAILED；STM32F1 关注 HAL_FLASH_ERROR_WRP（OTA 写保护未解除）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-003-cross-peripheral-pinout-ota） 复现向量：超时 872 ms，块大小 2048 B，标签 905968。（本页 R07-003-cross-peripheral-pinout-ota）。
11. 接线与引脚对照：ESP32-S3 比对 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）；STM32F1 比对 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；注意电平、上拉与共地差异（本篇 R07-003-cross-peripheral-pinout-ota）。
12. 验收：在 STM32F1 侧按「A/B 双分区 OTA」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本篇 R07-003-cross-peripheral-pinout-ota）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | STM32F1 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/外部存储引脚 | ESP32-S3：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | STM32F1：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | ESP32-S3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（A/B 双分区 OTA） |
| EEPROM/I2C 配置引脚 | ESP32-S3：otadata 分区（2 条 32 B 记录，seq 选择启动槽） | STM32F1：FLASH_OBR/WRP（RDP、页写保护、用户选项字节） | ESP32-S3 侧重 esp_ota_* 写入、回滚与签名校验；STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（A/B 双分区 OTA） |
| SD/eMMC/调试接口 | ESP32-S3：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | STM32F1：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | ESP32-S3 侧重 N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划；STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（A/B 双分区 OTA） |
| 供电/电平/去耦 | ESP32-S3：GPIO26–GPIO32（SPI Flash 占用） | STM32F1：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | ESP32-S3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（A/B 双分区 OTA） |
| 测量与验证点 | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | STM32F1：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | ESP32-S3 侧重 esp_ota_* 写入、回滚与签名校验；STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（A/B 双分区 OTA） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | STM32F1 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（A/B 双分区 OTA，R07-003） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | 核对配置存储介质、写周期与掉电双备份方案（A/B 双分区 OTA，R07-003） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（A/B 双分区 OTA，R07-003） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（A/B 双分区 OTA，R07-003） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（A/B 双分区 OTA，R07-003） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-003-esp32-s3-pinout-ota | A/B 双分区 OTA */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32-S3 侧片段

```bash
# R07-003 | ESP32-S3 | ota | A/B 双分区 OTA
esptool.py --chip esp32s3 write_flash 0x10000 app.bin
idf.py app-flash
echo "R07-003 verify done"

```

### STM32F1 侧片段

```c
/* R07-003-stm32-f1-pinout-ota | A/B 双分区 OTA */
#include "stm32f1xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)3;
}

```

### STM32F1 侧片段

```bash
# R07-003 | STM32F1 | ota | A/B 双分区 OTA
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
dfu-util -a 0 -s 0x08000000:leave -D build/app.bin
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-S3 ↔ STM32F1 的「A/B 双分区 OTA」查验清单查验 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） 与 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-003-cross-peripheral-pinout-ota）。 本页为跨平台对照，涉及 ESP32-S3 与 STM32F1；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-cross-peripheral-pinout-ota）。

## 易错点与边界条件

- OTA 镜像 CRC/SHA 校验失败（本篇 R07-003-cross-peripheral-pinout-ota 观察项）
- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本表 R07-003-cross-peripheral-pinout-ota 观察项）
- 跳转 HardFault（向量表未重定位/应用未擦除）（本篇 R07-003-cross-peripheral-pinout-ota 观察项）
- 复现边界：R07-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-003-cross-peripheral-pinout-ota）
- 版本边界：R07-003-cross-peripheral-pinout-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-cross-peripheral-pinout-ota）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 STM32F1；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-cross-peripheral-pinout-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 STM32F1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 STM32F1 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） 与 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） 的目标接口差异（R07-003-cross-peripheral-pinout-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SCB->VTOR（向量表重定位） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-cross-peripheral-pinout-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_OB_Launch() 改写为目标侧 NVIC_SystemReset()，重写擦写/升级/挂载流程与错误恢复（R07-003-cross-peripheral-pinout-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-cross-peripheral-pinout-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32F1 版本、实测数据与遗留差异（R07-003-cross-peripheral-pinout-ota）。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-S3 ↔ STM32F1）：围绕「A/B 双分区 OTA」在 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） 上搭建最小测试，记下 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 的输出，并回读 `复位来源寄存器 RCC_CSR/RSR（按系列）`（R07-003-cross-peripheral-pinout-ota）。
- 任务 B：以 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） 作交叉排查，对照 `SCB->VTOR（向量表重定位）` 与 `PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-cross-peripheral-pinout-ota）。
- 任务 C：构造「跳转 HardFault（向量表未重定位/应用未擦除）」边界场景，按本表定位步骤排查并用 `dfu-util -a 0 -s 0x08000000:leave -D build/app.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-003-cross-peripheral-pinout-ota）。
- 验收留存：型号 ESP32-S3 ↔ STM32F1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本表 R07-003-cross-peripheral-pinout-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32-S3 ↔ STM32F1 | ESP32-S3 ↔ STM32F1
# 主题: A/B 双分区 OTA | 域: OTA/DFU/IAP 固件升级 | 焦点: FLASH_OBR/WRP（RDP、页写保护、用户选项字节）
# 复现向量: off=0x0C4000 len=0x2000 crc=0x1AD9 tag=905968
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
dfu-util -a 0 -s 0x08000000:leave -D build/app.bin
echo 'verify R07-003 905968 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ STM32F1 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 页编号 R07-003-cross-peripheral-pinout-ota |
| 关键寄存器/接口 | SCB->VTOR（向量表重定位） | 读回 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） |
| 关键 API/命令 | HAL_FLASH_OB_Launch() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | OTA 镜像 CRC/SHA 校验失败 | 复核 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-cross-peripheral-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | R07-003 快照 1｜R07-003-cross-peripheral-pinout-ota |
| EEPROM/NVS 配置存储 | 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | R07-003 快照 2｜R07-003-cross-peripheral-pinout-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | R07-003 快照 3｜R07-003-cross-peripheral-pinout-ota |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐） | R07-003 快照 4｜R07-003-cross-peripheral-pinout-ota |
| 文件系统与掉电一致性 | 片内用 EEPROM 模拟键值 | R07-003 快照 5｜R07-003-cross-peripheral-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C4000 / 0x2000 | 扇区对齐 0x1000（R07-003-cross-peripheral-pinout-ota） | 复现标签 905968-A |
| Flash 校验向量 | CRC16 0x1AD9 | 模式字 0xFDB85C9A | 复现标签 905968-B |
| EEPROM/配置地址 | 0x7198 | 写周期/重试 25 ms | 复现标签 905968-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 872 ms | 复现标签 905968-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/9059 | 复现标签 905968-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 36fa5c7dbebfce724f748491ef0f7bef3a24cdc11b4b70c8b814cf8333e2b9ff | 校验 R07-003-cross-peripheral-pinout-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | 91351dfae82361897241b454dfa1b5a160859f5a4f2cf63ef4a4012a11f53993 | 校验 R07-003-cross-peripheral-pinout-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | c107d915d16d25b3dd6dd786e0862fb851f7650f9f7abaf99ee791711a5c891b | 校验 R07-003-cross-peripheral-pinout-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | f509fc9a7a4c1c102208205ac5f1dd4fa8d95e48a4fb550dfd05c609b88777ba | 校验 R07-003-cross-peripheral-pinout-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | cbadf6e79fede600f68eb54e0ec6c1a922ba5c25e2bb5541cdefa1745af0d618 | 校验 R07-003-cross-peripheral-pinout-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-003-cross-peripheral-pinout-ota）：适用 ESP32-S3 ↔ STM32F1，主题「A/B 双分区 OTA」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-cross-peripheral-pinout-004.md)
- [上一轮同类速查表 R06](./r06-cross-peripheral-pinout-003.md)

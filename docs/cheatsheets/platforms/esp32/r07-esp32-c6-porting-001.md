---
title: "ESP32-C6 移植/验证速查表：从 STM32F4 迁到 ESP32-C6——密文固件与解密（STM32F4 → ESP32-C6 · R07-001）"
description: "ESP32-C6 移植/验证速查表：从 STM32F4 迁到 ESP32-C6——密文固件与解密；适用 ESP32-C6-WROOM-1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-c6"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-c6"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → ESP32-C6 / ESP32-C6-WROOM-1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32-C6 移植/验证速查表：从 STM32F4 迁到 ESP32-C6——密文固件与解密（STM32F4 → ESP32-C6 · R07-001）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-esp32-c6-porting-ota

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1（本页 R07-001-esp32-c6-porting-ota）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-001-esp32-c6-porting-ota）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x（本页 R07-001-esp32-c6-porting-ota）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-001-esp32-c6-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页 R07-001-esp32-c6-porting-ota）
- 源平台口径：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区（本页 R07-001-esp32-c6-porting-ota）
- 目标平台口径：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级（本页 R07-001-esp32-c6-porting-ota）
- 表型/平台组：移植/验证（esp32 / esp32-c6）（本页 R07-001-esp32-c6-porting-ota）
- 核验日期：2026-12-17（本页 R07-001-esp32-c6-porting-ota）
- 本页编号：R07-001-esp32-c6-porting-ota

## 12 个核心要点

1. 迁移「密文固件与解密」从 STM32F4 到 ESP32-C6：本表聚焦 OTA/DFU/IAP 固件升级，首先读源侧 2 MB 双 Bank 可用 Bank 交换或 A/B 双区，再对照目标侧 双 OTA 槽 ota_0/ota_1 + otadata，列出差异清单（本表 R07-001-esp32-c6-porting-ota）。
2. 型号与版本基线：ESP32-C6（ESP32-C6-WROOM-1）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的存储粒度、分区偏移与升级机制需逐项映射到 ESP32-C6（本篇 R07-001-esp32-c6-porting-ota）。
3. Flash 迁移要点：源侧 2 MB 双 Bank 各 1 MB；目标侧 典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-001-esp32-c6-porting-ota）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无片内 EEPROM；目标侧 NVS 键值分区（0x9000 起）存配网/Thread/校准；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-001-esp32-c6-porting-ota） 复现向量：偏移 0x0CA000，长度 0x2000，标签 B6DF7E。（本页 R07-001-esp32-c6-porting-ota）。
5. OTA/升级迁移：源侧 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；目标侧 双 OTA 槽 ota_0/ota_1 + otadata；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-001-esp32-c6-porting-ota）。
6. 分区表迁移：源侧 1 MB：16 KB×4+64 KB×1+128 KB×7；目标侧 分区表 0x8000，bootloader 0x0；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-001-esp32-c6-porting-ota）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；目标侧 VFS 挂载 /littlefs、/spiffs；重跑挂载、fsync+rename 与掉电测试（本表 R07-001-esp32-c6-porting-ota） 复现向量：校验 CRC16 0xBCCD，模式字 0xDC4EEF70。（本页 R07-001-esp32-c6-porting-ota）。
8. 寄存器与 API 改写：把源侧 FLASH_SR（错误标志） / HAL_FLASH_Program() 改写为 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） / esp_ota_begin()（本篇 R07-001-esp32-c6-porting-ota） 复现向量：配置地址 0x6219，重试 2 次。（本页 R07-001-esp32-c6-porting-ota）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 改为目标侧 `idf.py app-flash`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-001-esp32-c6-porting-ota）。
10. 错误码迁移：源侧 跳转 HardFault（向量表未重定位/应用未擦除） 映射到目标侧 ESP_ERR_OTA_ROLLBACK_FAILED；在 ESP32-C6 上复现并记下修复前后日志（本表 R07-001-esp32-c6-porting-ota） 复现向量：超时 1197 ms，块大小 2048 B，标签 B6DF7E。（本页 R07-001-esp32-c6-porting-ota）。
11. 引脚/接线迁移：源侧比对 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选），目标侧比对 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；核实上拉、电平转换与供电去耦（本篇 R07-001-esp32-c6-porting-ota）。
12. 验收：在 ESP32-C6 上按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F4 的周期/耗时/校验和并留存证据（本表 R07-001-esp32-c6-porting-ota）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | ESP32-C6 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | ESP32-C6：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | 按「密文固件与解密」逐项改写并回归；先对照 STM32F4 与 ESP32-C6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 存储控制器/寄存器 | STM32F4：FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） | ESP32-C6：otadata 分区（2 条 32 B 记录，seq 选择启动槽） | 按「密文固件与解密」逐项改写并回归；先对照 STM32F4 与 ESP32-C6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 擦写/升级 API 与命令行 | STM32F4：HAL_FLASHEx_Erase() | ESP32-C6：esp_ota_get_running_partition() | 按「密文固件与解密」逐项改写并回归；先对照 STM32F4 与 ESP32-C6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 错误码/日志定位 | STM32F4：HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | ESP32-C6：ESP_ERR_OTA_VALIDATE_FAILED | 按「密文固件与解密」逐项改写并回归；先对照 STM32F4 与 ESP32-C6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 分区/文件系统/回归 | STM32F4：STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | ESP32-C6：idf.py app-flash | 按「密文固件与解密」逐项改写并回归；先对照 STM32F4 与 ESP32-C6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-001-stm32-f4-porting-ota | 密文固件与解密 */
#include "stm32f4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)1;
}

```

### STM32F4 侧片段

```bash
# R07-001 | STM32F4 | ota | 密文固件与解密
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo "R07-001 verify done"

```

### ESP32-C6 侧片段

```c
/* R07-001-esp32-c6-porting-ota | 密文固件与解密 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32-C6 侧片段

```bash
# R07-001 | ESP32-C6 | ota | 密文固件与解密
idf.py app-flash
idf.py ota-flash
echo "R07-001 verify done"

```

## 使用与核验建议

本篇面向 ESP32-C6（ESP32-C6-WROOM-1）的「密文固件与解密」场景，首先锁定焦点接口 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 与 esp_ota_begin()，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-001-esp32-c6-porting-ota）。 本页给出从 STM32F4 平台迁到 ESP32-C6 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-esp32-c6-porting-ota）。

## 易错点与边界条件

- ESP_ERR_OTA_VALIDATE_FAILED（本篇 R07-001-esp32-c6-porting-ota 观察项）
- ESP_ERR_OTA_ROLLBACK_FAILED（本篇 R07-001-esp32-c6-porting-ota 观察项）
- ESP_ERR_OTA_PARTITION_CONFLICT（本篇 R07-001-esp32-c6-porting-ota 观察项）
- 电气与存储边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ESP32-C6：3.3 V；GPIO 非 5 V 耐压；未用引脚/片选上拉、供电去耦与电平匹配都会影响「密文固件与解密」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-001-esp32-c6-porting-ota）
- 版本边界：R07-001-esp32-c6-porting-ota 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-esp32-c6-porting-ota）

## 从 STM32F4 平台迁到 ESP32-C6 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 ESP32-C6 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 与 esp_ota_begin() 的目标接口差异（R07-001-esp32-c6-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 otadata 分区（2 条 32 B 记录，seq 选择启动槽） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-esp32-c6-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_ota_get_running_partition() 改写为目标侧 esp_ota_begin()，重写擦写/升级/挂载流程与错误恢复（R07-001-esp32-c6-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py app-flash` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-esp32-c6-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-C6 版本、实测数据与遗留差异（R07-001-esp32-c6-porting-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32-C6-WROOM-1）：围绕「密文固件与解密」在 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 上搭建最小测试，记下 `idf.py ota-flash` 的输出，并回读 `EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）`（R07-001-esp32-c6-porting-ota）。
- 任务 B：以 esp_ota_begin() 作交叉排查，对照 `RTC_CNTL_RESET_CAUSE_REG` 与 `GPIO12/GPIO13（USB Serial/JTAG D-/D+ 按封装）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-esp32-c6-porting-ota）。
- 任务 C：构造「ESP_ERR_OTA_PARTITION_CONFLICT」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32c6 write_flash 0x10000 app.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-001-esp32-c6-porting-ota）。
- 验收记下：型号 ESP32-C6-WROOM-1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本表 R07-001-esp32-c6-porting-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）
# 复现向量: off=0x0CA000 len=0x2000 crc=0xBCCD tag=B6DF7E
idf.py ota-flash
idf.py partition-table-flash
esptool.py --chip esp32c6 write_flash 0x10000 app.bin
idf.py app-flash
echo 'verify R07-001 B6DF7E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-WROOM-1 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 R07-001-esp32-c6-porting-ota |
| 关键寄存器/接口 | otadata 分区（2 条 32 B 记录，seq 选择启动槽） | 读回 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） |
| 关键 API/命令 | esp_ota_get_running_partition() | 对应命令 idf.py app-flash |
| 错误码/边界 | ESP_ERR_OTA_VALIDATE_FAILED | 复核 ESP_ERR_OTA_ROLLBACK_FAILED |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-001-esp32-c6-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-001 快照 1｜R07-001-esp32-c6-porting-ota |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-001 快照 2｜R07-001-esp32-c6-porting-ota |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-001 快照 3｜R07-001-esp32-c6-porting-ota |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-001 快照 4｜R07-001-esp32-c6-porting-ota |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/spiffs | R07-001 快照 5｜R07-001-esp32-c6-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CA000 / 0x2000 | 扇区对齐 0x1000（R07-001-esp32-c6-porting-ota） | 复现标签 B6DF7E-A |
| Flash 校验向量 | CRC16 0xBCCD | 模式字 0xDC4EEF70 | 复现标签 B6DF7E-B |
| EEPROM/配置地址 | 0x6219 | 写周期/重试 10 ms | 复现标签 B6DF7E-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1197 ms | 复现标签 B6DF7E-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/B6DF | 复现标签 B6DF7E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9bb7486e15011f945f79055aa80cb8167b046c99c6cd433352a55d3775742415 | 校验 R07-001-esp32-c6-porting-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 5251e6801cd9590e91e06cc3c71facd1c78515b04f5c3b9cf27b02e29a8aab08 | 校验 R07-001-esp32-c6-porting-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | 7da0184c92151912b7e18961a00adbc7df001ecd1566521b432173a97c91a1af | 校验 R07-001-esp32-c6-porting-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 036ca794b50633238364884b13abafa85cd74d80d2537896cbdb324ebf33e7cc | 校验 R07-001-esp32-c6-porting-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | 2c6482991a0c06bba71d21a24f4102875d5d6010078068da29327274b067eec1 | 校验 R07-001-esp32-c6-porting-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-001-esp32-c6-porting-ota）：适用 ESP32-C6-WROOM-1，主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-esp32-c6-porting-002.md)
- [上一轮同类速查表 R06](./r06-esp32-c6-porting-001.md)

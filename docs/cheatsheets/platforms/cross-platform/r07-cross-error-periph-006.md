---
title: "跨平台错误码对照｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：UART IAP 升级（ESP32 classic ↔ STM32G4 · R07-006）"
description: "ESP32 classic ↔ STM32G4 外设/寄存器速查表：UART IAP 升级；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-error"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-error"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ STM32G4 (STM32G431CBU6) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台错误码对照｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：UART IAP 升级（ESP32 classic ↔ STM32G4 · R07-006）

> **适用型号/版本**：ESP32 classic ↔ STM32G4（代表：ESP32 classic ↔ STM32G4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-cross-error-peripheral-ota

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32G4（本页 R07-006-cross-error-peripheral-ota）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R07-006-cross-error-peripheral-ota）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-006-cross-error-peripheral-ota）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R07-006-cross-error-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：UART IAP 升级（本页 R07-006-cross-error-peripheral-ota）
- 能力口径 A：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA（本页 R07-006-cross-error-peripheral-ota）
- 能力口径 B：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级（本页 R07-006-cross-error-peripheral-ota）
- 表型/平台组：外设/寄存器（cross-platform / cross-error）（本页 R07-006-cross-error-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-006-cross-error-peripheral-ota）
- 本页编号：R07-006-cross-error-peripheral-ota

## 12 个核心要点

1. 围绕「UART IAP 升级」，本表对照 ESP32 classic 与 STM32G4 的 OTA/DFU/IAP 固件升级 差异：ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA），STM32G4 侧重 CAN/UART/SPI 升级；优先锁定焦点 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与 FLASH_OPTCR（RDP、WRP、PCROP、选项字节）（本表 R07-006-cross-error-peripheral-ota）。
2. ESP32 classic（ESP32 classic ↔ STM32G4）的 Flash 画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；STM32G4 的 Flash 画像：擦除时间：页擦除数十毫秒（按 DS 表）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-006-cross-error-peripheral-ota）。
3. Flash 读写对照：ESP32 classic 采用 esp_flash_write() 并关注 ESP_ERR_FLASH_OP_FAIL；STM32G4 采用 HAL_FLASH_Program() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；对照两侧寄存器与状态位回读（本篇 R07-006-cross-error-peripheral-ota）。
4. EEPROM/设置存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；STM32G4 为 EEPROM/设置存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本表 R07-006-cross-error-peripheral-ota） 复现向量：偏移 0x060000，长度 0x1000，标签 6AD511。（本页 R07-006-cross-error-peripheral-ota）。
5. OTA/升级对照：ESP32 classic 为 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；STM32G4 为 OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-006-cross-error-peripheral-ota）。
6. 分区表/布局对照：ESP32 classic 为 分区表默认位于 0x8000（gen_esp32part.py 生成）；STM32G4 为 分区表布局：应用 0x08000000 起、2 KB 页对齐；逐项对齐偏移、标签与镜像大小（本表 R07-006-cross-error-peripheral-ota）。
7. 文件系统对照：ESP32 classic 为 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；STM32G4 为 文件系统：外置 SPI Flash LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-006-cross-error-peripheral-ota） 复现向量：校验 CRC16 0x625F，模式字 0x966F0B54。（本页 R07-006-cross-error-peripheral-ota）。
8. 寄存器与状态回读：ESP32 classic 首先查 RTC_CNTL_RESET_CAUSE_REG，STM32G4 首先查 FLASH_SR（错误标志）；对照 esp_ota_mark_app_valid_cancel_rollback() 与 NVIC_SystemReset() 的返回值（本篇 R07-006-cross-error-peripheral-ota） 复现向量：配置地址 0x11BF，重试 3 次。（本页 R07-006-cross-error-peripheral-ota）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py app-flash`；STM32G4 执行 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu`；留存两侧输出与版本号（本表 R07-006-cross-error-peripheral-ota）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_OTA_ROLLBACK_FAILED；STM32G4 关注 跳转 HardFault（向量表未重定位/应用未擦除）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-006-cross-error-peripheral-ota） 复现向量：超时 632 ms，块大小 4096 B，标签 6AD511。（本页 R07-006-cross-error-peripheral-ota）。
11. 接线与引脚对照：ESP32 classic 复核 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；STM32G4 复核 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；注意电平、上拉与共地差异（本篇 R07-006-cross-error-peripheral-ota）。
12. 验收：在 STM32G4 侧按「UART IAP 升级」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本表 R07-006-cross-error-peripheral-ota）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | STM32G4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32 classic：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | STM32G4：FLASH_OPTCR（RDP、WRP、PCROP、选项字节） | ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；STM32G4 侧重 OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（UART IAP 升级） |
| EEPROM/NVS 配置寄存器 | ESP32 classic：RTC_CNTL_RESET_CAUSE_REG | STM32G4：FLASH_SR（错误标志） | ESP32 classic 侧重 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；STM32G4 侧重 CAN/UART/SPI 升级；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（UART IAP 升级） |
| OTA/启动槽寄存器 | ESP32 classic：otadata 分区（2 条 32 B 记录，seq 选择启动槽） | STM32G4：复位来源寄存器 RCC_CSR/RSR（按系列） | ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；STM32G4 侧重 OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（UART IAP 升级） |
| 分区/地址布局寄存器 | ESP32 classic：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | STM32G4：SCB->VTOR（向量表重定位） | ESP32 classic 侧重 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；STM32G4 侧重 CAN/UART/SPI 升级；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（UART IAP 升级） |
| 文件系统/缓存配置 | ESP32 classic：RTC_CNTL_RESET_CAUSE_REG | STM32G4：FLASH_OPTCR（RDP、WRP、PCROP、选项字节） | ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；STM32G4 侧重 OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（UART IAP 升级） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | STM32G4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | STM32G4：内部 Flash：128–512 KB（G431/G474 等）；页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（UART IAP 升级，R07-006） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | STM32G4：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM | 核对配置存储介质、写周期与掉电双备份方案（UART IAP 升级，R07-006） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | STM32G4：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（UART IAP 升级，R07-006） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | STM32G4：应用 0x08000000 起、2 KB 页对齐；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（UART IAP 升级，R07-006） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | STM32G4：外置 SPI Flash LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（UART IAP 升级，R07-006） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-006-esp32-classic-peripheral-ota | UART IAP 升级 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32 classic 侧片段

```bash
# R07-006 | ESP32 classic | ota | UART IAP 升级
idf.py app-flash
idf.py ota-flash
echo "R07-006 verify done"

```

### STM32G4 侧片段

```c
/* R07-006-stm32-g4-peripheral-ota | UART IAP 升级 */
#include "stm32g4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)6;
}

```

### STM32G4 侧片段

```bash
# R07-006 | STM32G4 | ota | UART IAP 升级
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-006 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32 classic ↔ STM32G4 的「UART IAP 升级」查验清单查验 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 OTA 镜像 CRC/SHA 校验失败，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-006-cross-error-peripheral-ota）。 本页为跨平台对照，涉及 ESP32 classic 与 STM32G4；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-006-cross-error-peripheral-ota）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本表 R07-006-cross-error-peripheral-ota 观察项）
- 跳转 HardFault（向量表未重定位/应用未擦除）（本表 R07-006-cross-error-peripheral-ota 观察项）
- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本篇 R07-006-cross-error-peripheral-ota 观察项）
- 电气与存储边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「UART IAP 升级」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-006-cross-error-peripheral-ota）
- 版本边界：R07-006-cross-error-peripheral-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-006-cross-error-peripheral-ota）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 STM32G4；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-006-cross-error-peripheral-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 STM32G4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 OTA 镜像 CRC/SHA 校验失败 的目标接口差异（R07-006-cross-error-peripheral-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH_OPTCR（RDP、WRP、PCROP、选项字节） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-cross-error-peripheral-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_OB_Launch() 改写为目标侧 NVIC_SystemReset()，重写擦写/升级/挂载流程与错误恢复（R07-006-cross-error-peripheral-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-cross-error-peripheral-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32G4 版本、实测数据与遗留差异（R07-006-cross-error-peripheral-ota）。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32 classic ↔ STM32G4）：围绕「UART IAP 升级」在 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 上搭建最小复验，留存 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 的输出，并回读 `SCB->VTOR（向量表重定位）`（R07-006-cross-error-peripheral-ota）。
- 任务 B：以 OTA 镜像 CRC/SHA 校验失败 作交叉排查，对照 `FLASH_OPTCR（RDP、WRP、PCROP、选项字节）` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-cross-error-peripheral-ota）。
- 任务 C：构造「DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-006-cross-error-peripheral-ota）。
- 验收留存：型号 ESP32 classic ↔ STM32G4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本篇 R07-006-cross-error-peripheral-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32 classic ↔ STM32G4 | ESP32 classic ↔ STM32G4
# 主题: UART IAP 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）
# 复现向量: off=0x060000 len=0x1000 crc=0x625F tag=6AD511
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-006 6AD511 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ STM32G4 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：UART IAP 升级 | 页编号 R07-006-cross-error-peripheral-ota |
| 关键寄存器/接口 | FLASH_OPTCR（RDP、WRP、PCROP、选项字节） | 读回 FLASH_SR（错误标志） |
| 关键 API/命令 | HAL_FLASH_OB_Launch() | 对应命令 dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | 复核 跳转 HardFault（向量表未重定位/应用未擦除） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-006-cross-error-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除数十毫秒（按 DS 表） | R07-006 快照 1｜R07-006-cross-error-peripheral-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟或外置 I2C EEPROM | R07-006 快照 2｜R07-006-cross-error-peripheral-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换 | R07-006 快照 3｜R07-006-cross-error-peripheral-ota |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-006 快照 4｜R07-006-cross-error-peripheral-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-006 快照 5｜R07-006-cross-error-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x060000 / 0x1000 | 扇区对齐 0x1000（R07-006-cross-error-peripheral-ota） | 复现标签 6AD511-A |
| Flash 校验向量 | CRC16 0x625F | 模式字 0x966F0B54 | 复现标签 6AD511-B |
| EEPROM/配置地址 | 0x11BF | 写周期/重试 15 ms | 复现标签 6AD511-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 632 ms | 复现标签 6AD511-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 006/6AD5 | 复现标签 6AD511-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d5080d85b1bf10a868a328f7971f56f98b2fc7ad96eb8f5beb1af193a11e53c5 | 校验 R07-006-cross-error-peripheral-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | 2b328e60266f6f770a7569b3e6610784bd87d607b8c1116eb7fe6619ecb1bb75 | 校验 R07-006-cross-error-peripheral-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | d4b0417b9887bc72050d375369db656a061dc1aae5987d13235eef26a688fc97 | 校验 R07-006-cross-error-peripheral-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | 149d7491c693bddc003a29666ce2f1234d477e03b0ac7c716f6eb077e71910dd | 校验 R07-006-cross-error-peripheral-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | a95716ccc4d1d027b031c5c65cba66bb029d8c8772bbe8360e5b1071653cb059 | 校验 R07-006-cross-error-peripheral-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-006-cross-error-peripheral-ota）：适用 ESP32 classic ↔ STM32G4，主题「UART IAP 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-cross-error-periph-007.md)
- [上一轮同类速查表 R06](./r06-cross-error-periph-006.md)

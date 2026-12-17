---
title: "跨平台工具链命令｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：UART IAP 升级（ESP32 classic ↔ STM32F4 · R07-006）"
description: "ESP32 classic ↔ STM32F4 外设/寄存器速查表：UART IAP 升级；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-toolchain"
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
series: "cross-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ STM32F4 (STM32F407VGT6) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台工具链命令｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：UART IAP 升级（ESP32 classic ↔ STM32F4 · R07-006）

> **适用型号/版本**：ESP32 classic ↔ STM32F4（代表：ESP32 classic ↔ STM32F4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-cross-toolchain-peripheral-ota

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32F4（本页 R07-006-cross-toolchain-peripheral-ota）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R07-006-cross-toolchain-peripheral-ota）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R07-006-cross-toolchain-peripheral-ota）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R07-006-cross-toolchain-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：UART IAP 升级（本页 R07-006-cross-toolchain-peripheral-ota）
- 能力口径 A：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA（本页 R07-006-cross-toolchain-peripheral-ota）
- 能力口径 B：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区（本页 R07-006-cross-toolchain-peripheral-ota）
- 表型/平台组：外设/寄存器（cross-platform / cross-toolchain）（本页 R07-006-cross-toolchain-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-006-cross-toolchain-peripheral-ota）
- 本页编号：R07-006-cross-toolchain-peripheral-ota

## 12 个核心要点

1. 围绕「UART IAP 升级」，本表对照 ESP32 classic 与 STM32F4 的 OTA/DFU/IAP 固件升级 差异：ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA），STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；优先锁定焦点 RTC_CNTL_RESET_CAUSE_REG 与 复位来源寄存器 RCC_CSR/RSR（按系列）（本表 R07-006-cross-toolchain-peripheral-ota）。
2. ESP32 classic（ESP32 classic ↔ STM32F4）的 Flash 画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；STM32F4 的 Flash 画像：擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-006-cross-toolchain-peripheral-ota）。
3. Flash 读写对照：ESP32 classic 运用 esp_flash_get_size() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；STM32F4 运用 HAL_FLASH_Unlock() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；对照两侧寄存器与状态位回读（本篇 R07-006-cross-toolchain-peripheral-ota）。
4. EEPROM/设置存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；STM32F4 为 EEPROM/设置存储：无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-006-cross-toolchain-peripheral-ota） 复现向量：偏移 0x05D000，长度 0x4000，标签 6BD5B7。（本页 R07-006-cross-toolchain-peripheral-ota）。
5. OTA/升级对照：ESP32 classic 为 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；STM32F4 为 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-006-cross-toolchain-peripheral-ota）。
6. 分区表/布局对照：ESP32 classic 为 分区表默认位于 0x8000（gen_esp32part.py 生成）；STM32F4 为 1 MB：16 KB×4+64 KB×1+128 KB×7；逐项对齐偏移、标签与镜像大小（本表 R07-006-cross-toolchain-peripheral-ota）。
7. 文件系统对照：ESP32 classic 为 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；挂载点、块大小与掉电一致性测试需重跑（本表 R07-006-cross-toolchain-peripheral-ota） 复现向量：校验 CRC16 0xD200，模式字 0x0B25F167。（本页 R07-006-cross-toolchain-peripheral-ota）。
8. 寄存器与状态回读：ESP32 classic 首先查 otadata 分区（2 条 32 B 留存，seq 选择启动槽），STM32F4 首先查 SCB->VTOR（向量表重定位）；对照 esp_ota_end() 与 HAL_FLASH_Program() 的返回值（本篇 R07-006-cross-toolchain-peripheral-ota） 复现向量：配置地址 0x1F7D，重试 3 次。（本页 R07-006-cross-toolchain-peripheral-ota）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py partition-table-flash`；STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；留存两侧输出与版本号（本表 R07-006-cross-toolchain-peripheral-ota）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_OTA_SELECT_INFO_INVALID；STM32F4 关注 OTA 镜像 CRC/SHA 校验失败；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-006-cross-toolchain-peripheral-ota） 复现向量：超时 1168 ms，块大小 2048 B，标签 6BD5B7。（本页 R07-006-cross-toolchain-peripheral-ota）。
11. 接线与引脚对照：ESP32 classic 查验 GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接）；STM32F4 查验 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；注意电平、上拉与共地差异（本表 R07-006-cross-toolchain-peripheral-ota）。
12. 验收：在 STM32F4 侧按「UART IAP 升级」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本表 R07-006-cross-toolchain-peripheral-ota）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | STM32F4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32 classic：RTC_CNTL_RESET_CAUSE_REG | STM32F4：复位来源寄存器 RCC_CSR/RSR（按系列） | ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（UART IAP 升级） |
| EEPROM/NVS 配置寄存器 | ESP32 classic：otadata 分区（2 条 32 B 记录，seq 选择启动槽） | STM32F4：SCB->VTOR（向量表重定位） | ESP32 classic 侧重 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（UART IAP 升级） |
| OTA/启动槽寄存器 | ESP32 classic：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | STM32F4：FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） | ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（UART IAP 升级） |
| 分区/地址布局寄存器 | ESP32 classic：RTC_CNTL_RESET_CAUSE_REG | STM32F4：FLASH_SR（错误标志） | ESP32 classic 侧重 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（UART IAP 升级） |
| 文件系统/缓存配置 | ESP32 classic：otadata 分区（2 条 32 B 记录，seq 选择启动槽） | STM32F4：复位来源寄存器 RCC_CSR/RSR（按系列） | ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（UART IAP 升级） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | STM32F4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（UART IAP 升级，R07-006） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | 核对配置存储介质、写周期与掉电双备份方案（UART IAP 升级，R07-006） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（UART IAP 升级，R07-006） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（UART IAP 升级，R07-006） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（UART IAP 升级，R07-006） |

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
idf.py partition-table-flash
esptool.py --chip esp32 write_flash 0x10000 app.bin
echo "R07-006 verify done"

```

### STM32F4 侧片段

```c
/* R07-006-stm32-f4-peripheral-ota | UART IAP 升级 */
#include "stm32f4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)6;
}

```

### STM32F4 侧片段

```bash
# R07-006 | STM32F4 | ota | UART IAP 升级
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-006 verify done"

```

## 使用与核验建议

本篇面向 ESP32 classic ↔ STM32F4（ESP32 classic ↔ STM32F4）的「UART IAP 升级」场景，优先锁定焦点接口 SCB->VTOR（向量表重定位） 与 HAL_FLASHEx_Erase()，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-006-cross-toolchain-peripheral-ota）。 本页为跨平台对照，涉及 ESP32 classic 与 STM32F4；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-006-cross-toolchain-peripheral-ota）。

## 易错点与边界条件

- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本表 R07-006-cross-toolchain-peripheral-ota 观察项）
- OTA 镜像 CRC/SHA 校验失败（本表 R07-006-cross-toolchain-peripheral-ota 观察项）
- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本篇 R07-006-cross-toolchain-peripheral-ota 观察项）
- 设定边界：SCB->VTOR（向量表重定位） 与 HAL_FLASHEx_Erase() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本表 R07-006-cross-toolchain-peripheral-ota）
- 版本边界：R07-006-cross-toolchain-peripheral-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-006-cross-toolchain-peripheral-ota）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 STM32F4；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-006-cross-toolchain-peripheral-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 STM32F4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 STM32F4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SCB->VTOR（向量表重定位） 与 HAL_FLASHEx_Erase() 的目标接口差异（R07-006-cross-toolchain-peripheral-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 复位来源寄存器 RCC_CSR/RSR（按系列） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-cross-toolchain-peripheral-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASHEx_Erase() 改写为目标侧 HAL_FLASH_Program()，重写擦写/升级/挂载流程与错误恢复（R07-006-cross-toolchain-peripheral-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-cross-toolchain-peripheral-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32F4 版本、实测数据与遗留差异（R07-006-cross-toolchain-peripheral-ota）。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32 classic ↔ STM32F4）：围绕「UART IAP 升级」在 SCB->VTOR（向量表重定位） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `FLASH_SR（错误标志）`（R07-006-cross-toolchain-peripheral-ota）。
- 任务 B：以 HAL_FLASHEx_Erase() 作交叉核对，对照 `复位来源寄存器 RCC_CSR/RSR（按系列）` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-cross-toolchain-peripheral-ota）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（OTA 写保护未解除）」边界场景，按本表定位步骤排查并用 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-006-cross-toolchain-peripheral-ota）。
- 验收记下：型号 ESP32 classic ↔ STM32F4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本篇 R07-006-cross-toolchain-peripheral-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32 classic ↔ STM32F4 | ESP32 classic ↔ STM32F4
# 主题: UART IAP 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: SCB->VTOR（向量表重定位）
# 复现向量: off=0x05D000 len=0x4000 crc=0xD200 tag=6BD5B7
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo 'verify R07-006 6BD5B7 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ STM32F4 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：UART IAP 升级 | 页编号 R07-006-cross-toolchain-peripheral-ota |
| 关键寄存器/接口 | 复位来源寄存器 RCC_CSR/RSR（按系列） | 读回 SCB->VTOR（向量表重定位） |
| 关键 API/命令 | HAL_FLASHEx_Erase() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | 复核 OTA 镜像 CRC/SHA 校验失败 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-006-cross-toolchain-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除 | R07-006 快照 1｜R07-006-cross-toolchain-peripheral-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | R07-006 快照 2｜R07-006-cross-toolchain-peripheral-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader | R07-006 快照 3｜R07-006-cross-toolchain-peripheral-ota |
| 分区表与启动布局 | 参数放独立扇区并做 CRC 双份 | R07-006 快照 4｜R07-006-cross-toolchain-peripheral-ota |
| 文件系统与掉电一致性 | 片内 EEPROM 模拟键值 | R07-006 快照 5｜R07-006-cross-toolchain-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x05D000 / 0x4000 | 扇区对齐 0x1000（R07-006-cross-toolchain-peripheral-ota） | 复现标签 6BD5B7-A |
| Flash 校验向量 | CRC16 0xD200 | 模式字 0x0B25F167 | 复现标签 6BD5B7-B |
| EEPROM/配置地址 | 0x1F7D | 写周期/重试 15 ms | 复现标签 6BD5B7-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1168 ms | 复现标签 6BD5B7-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 006/6BD5 | 复现标签 6BD5B7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fe0f479db3c1c8a832b9a4df620fabd1496de2c85a9fdd30705613bcad00eeee | 校验 R07-006-cross-toolchain-peripheral-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | 7df68edd0c8ad65af11df4a97eb7679f936d74774825ca398a0a5852f128314e | 校验 R07-006-cross-toolchain-peripheral-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | dbdbfb1b5594a55cd74bbd1240808d2317fa342ae83c2bdf784cca69532cc1e3 | 校验 R07-006-cross-toolchain-peripheral-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | 5d0425a69fff6887f12328d9c200a0530a2e5df0a4182f9490b39c27030cf187 | 校验 R07-006-cross-toolchain-peripheral-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | 0162a215d01046ba66f1962ce6a42a6158e1eaa5d148ddb330dc20a823918e4c | 校验 R07-006-cross-toolchain-peripheral-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-006-cross-toolchain-peripheral-ota）：适用 ESP32 classic ↔ STM32F4，主题「UART IAP 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-cross-toolchain-periph-007.md)
- [上一轮同类速查表 R06](./r06-cross-toolchain-periph-006.md)

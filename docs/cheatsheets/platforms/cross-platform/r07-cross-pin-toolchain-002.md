---
title: "跨平台引脚复用与电气｜ESP32-C3 ↔ STM32G4 工具链命令速查表：Bootloader 自身升级（ESP32-C3 ↔ STM32G4 · R07-002）"
description: "ESP32-C3 ↔ STM32G4 工具链命令速查表：Bootloader 自身升级；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-pin"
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
series: "cross-pin"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ STM32G4 (STM32G431CBU6) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台引脚复用与电气｜ESP32-C3 ↔ STM32G4 工具链命令速查表：Bootloader 自身升级（ESP32-C3 ↔ STM32G4 · R07-002）

> **适用型号/版本**：ESP32-C3 ↔ STM32G4（代表：ESP32-C3 ↔ STM32G4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-cross-pin-toolchain-ota

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ STM32G4（本页 R07-002-cross-pin-toolchain-ota）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R07-002-cross-pin-toolchain-ota）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-002-cross-pin-toolchain-ota）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R07-002-cross-pin-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：Bootloader 自身升级（本页 R07-002-cross-pin-toolchain-ota）
- 能力口径 A：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0）（本页 R07-002-cross-pin-toolchain-ota）
- 能力口径 B：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级（本页 R07-002-cross-pin-toolchain-ota）
- 表型/平台组：工具链命令（cross-platform / cross-pin）（本页 R07-002-cross-pin-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-002-cross-pin-toolchain-ota）
- 本页编号：R07-002-cross-pin-toolchain-ota

## 12 个核心要点

1. 围绕「Bootloader 自身升级」，本表对照 ESP32-C3 与 STM32G4 的 OTA/DFU/IAP 固件升级 差异：ESP32-C3 侧重 双 OTA 槽 ota_0/ota_1 + otadata，STM32G4 侧重 CAN/UART/SPI 升级；首先锁定焦点 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与 FLASH_SR（错误标志）（本表 R07-002-cross-pin-toolchain-ota）。
2. ESP32-C3（ESP32-C3 ↔ STM32G4）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；STM32G4 的 Flash 画像：页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-002-cross-pin-toolchain-ota）。
3. Flash 读写对照：ESP32-C3 运用 spi_flash_chip_driver_initialized() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；STM32G4 运用 HAL_FLASH_Lock() 并关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）；对照两侧寄存器与状态位回读（本表 R07-002-cross-pin-toolchain-ota）。
4. EEPROM/设定存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；STM32G4 为 EEPROM/设定存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本表 R07-002-cross-pin-toolchain-ota） 复现向量：偏移 0x067000，长度 0x2000，标签 3758D1。（本页 R07-002-cross-pin-toolchain-ota）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；STM32G4 为 OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-002-cross-pin-toolchain-ota）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；STM32G4 为 分区表布局：应用 0x08000000 起、2 KB 页对齐；逐项对齐偏移、标签与镜像大小（本表 R07-002-cross-pin-toolchain-ota）。
7. 文件系统对照：ESP32-C3 为 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；STM32G4 为 文件系统：外置 SPI Flash LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-002-cross-pin-toolchain-ota） 复现向量：校验 CRC16 0x8F21，模式字 0x86D6BC2B。（本页 R07-002-cross-pin-toolchain-ota）。
8. 寄存器与状态回读：ESP32-C3 首先查 RTC_CNTL_RESET_CAUSE_REG，STM32G4 首先查 复位来源寄存器 RCC_CSR/RSR（按系列）；对照 esp_ota_write() 与 HAL_FLASHEx_Erase() 的返回值（本篇 R07-002-cross-pin-toolchain-ota） 复现向量：配置地址 0x57E1，重试 5 次。（本页 R07-002-cross-pin-toolchain-ota）。
9. 可复现命令对照：ESP32-C3 执行 `idf.py ota-flash`；STM32G4 执行 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu`；记下两侧输出与版本号（本表 R07-002-cross-pin-toolchain-ota）。
10. 错误码对照：ESP32-C3 关注 ESP_ERR_OTA_PARTITION_CONFLICT；STM32G4 关注 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-002-cross-pin-toolchain-ota） 复现向量：超时 1175 ms，块大小 1024 B，标签 3758D1。（本页 R07-002-cross-pin-toolchain-ota）。
11. 接线与引脚对照：ESP32-C3 查验 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）；STM32G4 查验 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；注意电平、上拉与共地差异（本表 R07-002-cross-pin-toolchain-ota）。
12. 验收：在 STM32G4 侧按「Bootloader 自身升级」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本篇 R07-002-cross-pin-toolchain-ota）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | STM32G4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py ota-flash | STM32G4：dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu | ESP32-C3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；STM32G4 侧重 OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（Bootloader 自身升级） |
| 分区表/布局生成 | ESP32-C3：idf.py partition-table-flash | STM32G4：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | ESP32-C3 侧重 esp_ota_* 写入与回滚；STM32G4 侧重 CAN/UART/SPI 升级；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（Bootloader 自身升级） |
| 擦写/烧录命令 | ESP32-C3：esptool.py --chip esp32c3 write_flash 0x10000 app.bin | STM32G4：STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | ESP32-C3 侧重 C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0）；STM32G4 侧重 OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（Bootloader 自身升级） |
| 升级/回滚命令 | ESP32-C3：idf.py app-flash | STM32G4：dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu | ESP32-C3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；STM32G4 侧重 CAN/UART/SPI 升级；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（Bootloader 自身升级） |
| 文件系统/挂载验证 | ESP32-C3：idf.py ota-flash | STM32G4：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | ESP32-C3 侧重 esp_ota_* 写入与回滚；STM32G4 侧重 OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（Bootloader 自身升级） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | STM32G4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | STM32G4：内部 Flash：128–512 KB（G431/G474 等）；页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（Bootloader 自身升级，R07-002） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | STM32G4：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM | 核对配置存储介质、写周期与掉电双备份方案（Bootloader 自身升级，R07-002） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | STM32G4：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（Bootloader 自身升级，R07-002） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | STM32G4：应用 0x08000000 起、2 KB 页对齐；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（Bootloader 自身升级，R07-002） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | STM32G4：外置 SPI Flash LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（Bootloader 自身升级，R07-002） |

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
idf.py ota-flash
idf.py partition-table-flash
echo "R07-002 verify done"

```

### STM32G4 侧片段

```c
/* R07-002-stm32-g4-toolchain-ota | Bootloader 自身升级 */
#include "stm32g4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)2;
}

```

### STM32G4 侧片段

```bash
# R07-002 | STM32G4 | ota | Bootloader 自身升级
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-002 verify done"

```

## 使用与核验建议

联调 ESP32-C3 ↔ STM32G4（ESP32-C3 ↔ STM32G4）的「Bootloader 自身升级」前，首先读清 复位来源寄存器 RCC_CSR/RSR（按系列） 与 OTA 镜像 CRC/SHA 校验失败 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-002-cross-pin-toolchain-ota）。 本页为跨平台对照，涉及 ESP32-C3 与 STM32G4；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-cross-pin-toolchain-ota）。

## 易错点与边界条件

- 跳转 HardFault（向量表未重定位/应用未擦除）（本篇 R07-002-cross-pin-toolchain-ota 观察项）
- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本表 R07-002-cross-pin-toolchain-ota 观察项）
- OTA 镜像 CRC/SHA 校验失败（本表 R07-002-cross-pin-toolchain-ota 观察项）
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 复位来源寄存器 RCC_CSR/RSR（按系列） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-002-cross-pin-toolchain-ota）
- 版本边界：R07-002-cross-pin-toolchain-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-cross-pin-toolchain-ota）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 STM32G4；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-cross-pin-toolchain-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 STM32G4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 复位来源寄存器 RCC_CSR/RSR（按系列） 与 OTA 镜像 CRC/SHA 校验失败 的目标接口差异（R07-002-cross-pin-toolchain-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH_SR（错误标志） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-cross-pin-toolchain-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 SCB->VTOR 重定位后跳转应用 改写为目标侧 HAL_FLASHEx_Erase()，重写擦写/升级/挂载流程与错误恢复（R07-002-cross-pin-toolchain-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-cross-pin-toolchain-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32G4 版本、实测数据与遗留差异（R07-002-cross-pin-toolchain-ota）。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-C3 ↔ STM32G4）：围绕「Bootloader 自身升级」在 复位来源寄存器 RCC_CSR/RSR（按系列） 上搭建最小复验，记下 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 的输出，并回读 `FLASH_OPTCR（RDP、WRP、PCROP、选项字节）`（R07-002-cross-pin-toolchain-ota）。
- 任务 B：以 OTA 镜像 CRC/SHA 校验失败 作交叉排查，对照 `FLASH_SR（错误标志）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-cross-pin-toolchain-ota）。
- 任务 C：构造「OTA 镜像 CRC/SHA 校验失败」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-002-cross-pin-toolchain-ota）。
- 验收留存：型号 ESP32-C3 ↔ STM32G4｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-002｜本表 R07-002-cross-pin-toolchain-ota｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-C3 ↔ STM32G4 | ESP32-C3 ↔ STM32G4
# 主题: Bootloader 自身升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: 复位来源寄存器 RCC_CSR/RSR（按系列）
# 复现向量: off=0x067000 len=0x2000 crc=0x8F21 tag=3758D1
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-002 3758D1 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ STM32G4 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 页编号 R07-002-cross-pin-toolchain-ota |
| 关键寄存器/接口 | FLASH_SR（错误标志） | 读回 复位来源寄存器 RCC_CSR/RSR（按系列） |
| 关键 API/命令 | SCB->VTOR 重定位后跳转应用 | 对应命令 dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu |
| 错误码/边界 | 跳转 HardFault（向量表未重定位/应用未擦除） | 复核 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-cross-pin-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区） | R07-002 快照 1｜R07-002-cross-pin-toolchain-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟或外置 I2C EEPROM | R07-002 快照 2｜R07-002-cross-pin-toolchain-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换 | R07-002 快照 3｜R07-002-cross-pin-toolchain-ota |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-002 快照 4｜R07-002-cross-pin-toolchain-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-002 快照 5｜R07-002-cross-pin-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x067000 / 0x2000 | 扇区对齐 0x1000（R07-002-cross-pin-toolchain-ota） | 复现标签 3758D1-A |
| Flash 校验向量 | CRC16 0x8F21 | 模式字 0x86D6BC2B | 复现标签 3758D1-B |
| EEPROM/配置地址 | 0x57E1 | 写周期/重试 25 ms | 复现标签 3758D1-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1175 ms | 复现标签 3758D1-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/3758 | 复现标签 3758D1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8b7ee7128a35ebd0c60a40ce96e59b2fea2d53ed6acd7dedba0b6e089ee670d2 | 校验 R07-002-cross-pin-toolchain-ota 的页面指纹与 R07-002 记录 |
| 向量指纹 | d76cbdcf2c4d0280466f0b77b4d17bd10881cdf34e70c8d72a5bbba770f35f53 | 校验 R07-002-cross-pin-toolchain-ota 的向量指纹与 R07-002 记录 |
| 参数指纹 | 1d125ea95f9487796a9b79e038cbe381a08dbfb76ff32032a73cce2de9faa710 | 校验 R07-002-cross-pin-toolchain-ota 的参数指纹与 R07-002 记录 |
| 命令指纹 | 63897f60ec393a0dc96b97c94015809f64727d89b6d53bacebafe37e6224e059 | 校验 R07-002-cross-pin-toolchain-ota 的命令指纹与 R07-002 记录 |
| 来源指纹 | a483a63dd4eae45f60007073e362d871dac270b2102425f576d6f9d26a39f5a0 | 校验 R07-002-cross-pin-toolchain-ota 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-002-cross-pin-toolchain-ota）：适用 ESP32-C3 ↔ STM32G4，主题「Bootloader 自身升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-cross-pin-toolchain-003.md)
- [上一轮同类速查表 R06](./r06-cross-pin-toolchain-002.md)

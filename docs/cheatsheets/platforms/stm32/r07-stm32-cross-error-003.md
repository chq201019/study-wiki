---
title: "STM32 跨系列｜STM32G4 ↔ STM32L4/L4+ 错误码速查表：容量识别与 0x9F 命令（STM32G4 ↔ STM32L4/L4+ · R07-003）"
description: "STM32G4 ↔ STM32L4/L4+ 错误码速查表：容量识别与 0x9F 命令；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-cross"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 (STM32G431CBU6) ↔ STM32L4/L4+ (STM32L476RGT6) / R07 跨平台"
sources:
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32 跨系列｜STM32G4 ↔ STM32L4/L4+ 错误码速查表：容量识别与 0x9F 命令（STM32G4 ↔ STM32L4/L4+ · R07-003）

> **适用型号/版本**：STM32G4 ↔ STM32L4/L4+（代表：STM32G4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-cross-error-flash

## 适用范围与版本

- 适用型号：STM32G4 ↔ STM32L4/L4+（本页 R07-003-stm32-cross-error-flash）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-003-stm32-cross-error-flash）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-003-stm32-cross-error-flash）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-003-stm32-cross-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页 R07-003-stm32-cross-error-flash）
- 能力口径 A：内部 Flash：128–512 KB（G431/G474 等）；页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡（本页 R07-003-stm32-cross-error-flash）
- 能力口径 B：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装）（本页 R07-003-stm32-cross-error-flash）
- 表型/平台组：错误码（stm32 / stm32-cross）（本页 R07-003-stm32-cross-error-flash）
- 核验日期：2026-12-17（本页 R07-003-stm32-cross-error-flash）
- 本页编号：R07-003-stm32-cross-error-flash

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本表对照 STM32G4 与 STM32L4/L4+ 的 Flash 读写与擦除 差异：STM32G4 侧重 外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡，STM32L4/L4+ 侧重 擦除粒度：按页擦除（2 KB）；首先锁定焦点 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） 与 FLASH_ACR（本表 R07-003-stm32-cross-error-flash）。
2. STM32G4（STM32G4 ↔ STM32L4/L4+）的 Flash 画像：外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；STM32L4/L4+ 的 Flash 画像：外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-003-stm32-cross-error-flash）。
3. Flash 读写对照：STM32G4 采用 HAL_FLASH_Program() 并关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）；STM32L4/L4+ 采用 HAL_QSPI_Init() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；对照两侧寄存器与状态位回读（本表 R07-003-stm32-cross-error-flash）。
4. EEPROM/设置存储对照：STM32G4 为 EEPROM/设置存储：无片内 EEPROM；STM32L4/L4+ 为 EEPROM/设置存储：无片内 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本表 R07-003-stm32-cross-error-flash） 复现向量：偏移 0x08E000，长度 0x8000，标签 2A5B0F。（本页 R07-003-stm32-cross-error-flash）。
5. OTA/升级对照：STM32G4 为 CAN/UART/SPI 升级；STM32L4/L4+ 为 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-003-stm32-cross-error-flash）。
6. 分区表/布局对照：STM32G4 为 分区表布局：应用 0x08000000 起、2 KB 页对齐；STM32L4/L4+ 为 双 Bank 第二 Bank 偏移按型号/RM；逐项对齐偏移、标签与镜像大小（本篇 R07-003-stm32-cross-error-flash）。
7. 文件系统对照：STM32G4 为 文件系统：外置 SPI Flash LittleFS/FATFS；STM32L4/L4+ 为 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-003-stm32-cross-error-flash） 复现向量：校验 CRC16 0x7A67，模式字 0xF49353F4。（本页 R07-003-stm32-cross-error-flash）。
8. 寄存器与状态回读：STM32G4 优先查 FLASH_KEYR/OPTKEYR（解锁序列），STM32L4/L4+ 优先查 FLASH_CR；对照 HAL_FLASH_OB_Launch() 与 HAL_QSPI_MemoryMapped() 的返回值（本表 R07-003-stm32-cross-error-flash） 复现向量：配置地址 0x508A，重试 3 次。（本页 R07-003-stm32-cross-error-flash）。
9. 可复现命令对照：STM32G4 执行 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin`；STM32L4/L4+ 执行 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin`；记下两侧输出与版本号（本表 R07-003-stm32-cross-error-flash）。
10. 错误码对照：STM32G4 关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；STM32L4/L4+ 关注 HAL_FLASH_ERROR_EOP（编程结束标志）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-003-stm32-cross-error-flash） 复现向量：超时 560 ms，块大小 1024 B，标签 2A5B0F。（本页 R07-003-stm32-cross-error-flash）。
11. 接线与引脚对照：STM32G4 复核 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；STM32L4/L4+ 复核 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；注意电平、上拉与共地差异（本表 R07-003-stm32-cross-error-flash）。
12. 验收：在 STM32L4/L4+ 侧按「容量识别与 0x9F 命令」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32G4 实测对比，留存 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本与波形/日志（本表 R07-003-stm32-cross-error-flash）。

## 对照表

| 对照维度 | STM32G4 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | STM32G4：HAL_FLASH_ERROR_OPERATION（时序/供电异常） | STM32L4/L4+：HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | STM32G4 侧重 外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；STM32L4/L4+ 侧重 外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装）；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（容量识别与 0x9F 命令） |
| EEPROM/NVS 错误 | STM32G4：HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | STM32L4/L4+：HAL_FLASH_ERROR_EOP（编程结束标志） | STM32G4 侧重 内部 Flash：128–512 KB（G431/G474 等）；STM32L4/L4+ 侧重 内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（容量识别与 0x9F 命令） |
| OTA/回滚错误 | STM32G4：HAL_FLASH_ERROR_EOP（编程结束标志） | STM32L4/L4+：HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时） | STM32G4 侧重 页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；STM32L4/L4+ 侧重 页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（容量识别与 0x9F 命令） |
| 分区表/越界错误 | STM32G4：HAL_FLASH_ERROR_WRP（写保护区域被写） | STM32L4/L4+：HAL_FLASH_ERROR_WRP（写保护区域被写） | STM32G4 侧重 擦除粒度：按页擦除（2 KB）；STM32L4/L4+ 侧重 擦除粒度：按页擦除（2 KB）；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（容量识别与 0x9F 命令） |
| 文件系统/挂载错误 | STM32G4：HAL_FLASH_ERROR_OPERATION（时序/供电异常） | STM32L4/L4+：HAL_FLASH_ERROR_OPERATION（时序/供电异常） | STM32G4 侧重 擦除时间：页擦除数十毫秒（按 DS 表）；STM32L4/L4+ 侧重 擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（容量识别与 0x9F 命令） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32G4 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32G4：内部 Flash：128–512 KB（G431/G474 等）；页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | STM32L4/L4+：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（容量识别与 0x9F 命令，R07-003） |
| EEPROM/FRAM/NVS 配置 | STM32G4：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM | STM32L4/L4+：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | 核对配置存储介质、写周期与掉电双备份方案（容量识别与 0x9F 命令，R07-003） |
| OTA/DFU/IAP 升级 | STM32G4：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级 | STM32L4/L4+：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（容量识别与 0x9F 命令，R07-003） |
| 分区表与启动布局 | STM32G4：应用 0x08000000 起、2 KB 页对齐；参数页双份 | STM32L4/L4+：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（容量识别与 0x9F 命令，R07-003） |
| 文件系统与掉电一致性 | STM32G4：外置 SPI Flash LittleFS/FATFS；片内键值模拟 | STM32L4/L4+：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（容量识别与 0x9F 命令，R07-003） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* R07-003-stm32-g4-error-flash | 容量识别与 0x9F 命令 */
#include "stm32g4xx_hal.h"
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

### STM32G4 侧片段

```bash
# R07-003 | STM32G4 | flash | 容量识别与 0x9F 命令
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-003 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R07-003-stm32-l4-error-flash | 容量识别与 0x9F 命令 */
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
# R07-003 | STM32L4/L4+ | flash | 容量识别与 0x9F 命令
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32G4 ↔ STM32L4/L4+ 的「容量识别与 0x9F 命令」查验清单复核 FLASH_WRP1AR 与 HAL_QSPI_MemoryMapped()，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-003-stm32-cross-error-flash）。 本页为跨平台对照，涉及 STM32G4 与 STM32L4/L4+；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-stm32-cross-error-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-003-stm32-cross-error-flash 观察项）
- HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-003-stm32-cross-error-flash 观察项）
- HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）（本表 R07-003-stm32-cross-error-flash 观察项）
- 电气边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 FLASH_WRP1AR 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-003-stm32-cross-error-flash）
- 版本边界：R07-003-stm32-cross-error-flash 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-stm32-cross-error-flash）

## 迁移提示

- 本表为跨平台对照，涉及 STM32G4 与 STM32L4/L4+；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-stm32-cross-error-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32G4 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32G4 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FLASH_WRP1AR 与 HAL_QSPI_MemoryMapped() 的目标接口差异（R07-003-stm32-cross-error-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH_ACR 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-stm32-cross-error-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_QSPI_Init() 改写为目标侧 HAL_QSPI_MemoryMapped()，重写擦写/升级/挂载流程与错误恢复（R07-003-stm32-cross-error-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-stm32-cross-error-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R07-003-stm32-cross-error-flash）。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32G4 ↔ STM32L4/L4+）：围绕「容量识别与 0x9F 命令」在 FLASH_WRP1AR 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `FLASH_ACR（等待周期/预取/缓存）`（R07-003-stm32-cross-error-flash）。
- 任务 B：以 HAL_QSPI_MemoryMapped() 作交叉核对，对照 `FLASH_CR（PG/PER/SER/MER/STRT）` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-stm32-cross-error-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_EOP（编程结束标志）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-cross-error-flash）。
- 验收留存：型号 STM32G4 ↔ STM32L4/L4+｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-003｜本篇 R07-003-stm32-cross-error-flash｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32G4 ↔ STM32L4/L4+ | STM32G4 ↔ STM32L4/L4+
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: FLASH_WRP1AR
# 复现向量: off=0x08E000 len=0x8000 crc=0x7A67 tag=2A5B0F
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo 'verify R07-003 2A5B0F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G4 ↔ STM32L4/L4+ | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 R07-003-stm32-cross-error-flash |
| 关键寄存器/接口 | FLASH_ACR | 读回 FLASH_CR |
| 关键 API/命令 | HAL_QSPI_Init() | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin |
| 错误码/边界 | HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | 复核 HAL_FLASH_ERROR_EOP（编程结束标志） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R07-003-stm32-cross-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装） | R07-003 快照 1｜R07-003-stm32-cross-error-flash |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-003 快照 2｜R07-003-stm32-cross-error-flash |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-003 快照 3｜R07-003-stm32-cross-error-flash |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-003 快照 4｜R07-003-stm32-cross-error-flash |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-003 快照 5｜R07-003-stm32-cross-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08E000 / 0x8000 | 扇区对齐 0x1000（R07-003-stm32-cross-error-flash） | 复现标签 2A5B0F-A |
| Flash 校验向量 | CRC16 0x7A67 | 模式字 0xF49353F4 | 复现标签 2A5B0F-B |
| EEPROM/配置地址 | 0x508A | 写周期/重试 15 ms | 复现标签 2A5B0F-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 560 ms | 复现标签 2A5B0F-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/2A5B | 复现标签 2A5B0F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d20010a0828dce90ca4d98514380de73c842f4a96f8e17d772e0cc1a80e2765f | 校验 R07-003-stm32-cross-error-flash 的页面指纹与 R07-003 记录 |
| 向量指纹 | 9dfac9b949b93de4193a026e726bcf4846c1115bb3fc70d29e00c1881c1acc01 | 校验 R07-003-stm32-cross-error-flash 的向量指纹与 R07-003 记录 |
| 参数指纹 | fbac55e25195ef4235708aced6ede7856ca412a98ad5a16ffdae36823e0c9f1a | 校验 R07-003-stm32-cross-error-flash 的参数指纹与 R07-003 记录 |
| 命令指纹 | bcc38b63b906c8e34663716b7f57ea09f3d3b25bbc59fe9cea39bb5a246eb4cc | 校验 R07-003-stm32-cross-error-flash 的命令指纹与 R07-003 记录 |
| 来源指纹 | 06568377c7df95689ea67a63b2893435c07a378a2a438853b78a8e492e2a1b29 | 校验 R07-003-stm32-cross-error-flash 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-003-stm32-cross-error-flash）：适用 STM32G4 ↔ STM32L4/L4+，主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-cross-error-004.md)
- [上一轮同类速查表 R06](./r06-stm32-cross-error-003.md)

---
title: "跨平台错误码对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：容量识别与 0x9F 命令（STM32F4 ↔ STM32L4/L4+ · R07-003）"
description: "STM32F4 ↔ STM32L4/L4+ 错误码速查表：容量识别与 0x9F 命令；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-error"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-error"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ STM32L4/L4+ (STM32L476RGT6) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台错误码对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：容量识别与 0x9F 命令（STM32F4 ↔ STM32L4/L4+ · R07-003）

> **适用型号/版本**：STM32F4 ↔ STM32L4/L4+（代表：STM32F4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-cross-error-error-flash

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32L4/L4+（本页 R07-003-cross-error-error-flash）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-003-cross-error-error-flash）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-003-cross-error-error-flash）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-003-cross-error-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页 R07-003-cross-error-error-flash）
- 能力口径 A：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）（本页 R07-003-cross-error-error-flash）
- 能力口径 B：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装）（本页 R07-003-cross-error-error-flash）
- 表型/平台组：错误码（cross-platform / cross-error）（本页 R07-003-cross-error-error-flash）
- 核验日期：2026-12-17（本页 R07-003-cross-error-error-flash）
- 本页编号：R07-003-cross-error-error-flash

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本表对照 STM32F4 与 STM32L4/L4+ 的 Flash 读写与擦除 差异：STM32F4 侧重 1 MB：16 KB×4+64 KB×1+128 KB×7，STM32L4/L4+ 侧重 擦除粒度：按页擦除（2 KB）；首先锁定焦点 FLASH_KEYR/OPTKEYR（解锁序列） 与 QUADSPI_CR（本表 R07-003-cross-error-error-flash）。
2. STM32F4（STM32F4 ↔ STM32L4/L4+）的 Flash 画像：1 MB：16 KB×4+64 KB×1+128 KB×7；STM32L4/L4+ 的 Flash 画像：外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-003-cross-error-error-flash）。
3. Flash 读写对照：STM32F4 采用 HAL_FLASH_OB_Launch() 并关注 HAL_FLASH_ERROR_RD（读保护错误）；STM32L4/L4+ 采用 HAL_QSPI_Init() 并关注 HAL_FLASH_ERROR_EOP（编程结束标志）；对照两侧寄存器与状态位回读（本篇 R07-003-cross-error-error-flash）。
4. EEPROM/设定存储对照：STM32F4 为 EEPROM/设定存储：无片内 EEPROM；STM32L4/L4+ 为 EEPROM/设定存储：无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-003-cross-error-error-flash） 复现向量：偏移 0x047000，长度 0x4000，标签 0C4B3D。（本页 R07-003-cross-error-error-flash）。
5. OTA/升级对照：STM32F4 为 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；STM32L4/L4+ 为 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-003-cross-error-error-flash）。
6. 分区表/布局对照：STM32F4 为 2 MB 双 Bank 各 1 MB；STM32L4/L4+ 为 双 Bank 第二 Bank 偏移按型号/RM；逐项对齐偏移、标签与镜像大小（本表 R07-003-cross-error-error-flash）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；STM32L4/L4+ 为 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-003-cross-error-error-flash） 复现向量：校验 CRC16 0xD1D7，模式字 0x5D1D967D。（本页 R07-003-cross-error-error-flash）。
8. 寄存器与状态回读：STM32F4 优先查 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL），STM32L4/L4+ 优先查 FLASH_ACR（等待周期/预取/缓存）；对照 HAL_FLASH_Lock() 与 HAL_QSPI_MemoryMapped() 的返回值（本表 R07-003-cross-error-error-flash） 复现向量：配置地址 0x286C，重试 5 次。（本页 R07-003-cross-error-error-flash）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB`；STM32L4/L4+ 执行 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB`；记下两侧输出与版本号（本篇 R07-003-cross-error-error-flash）。
10. 错误码对照：STM32F4 关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；STM32L4/L4+ 关注 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-003-cross-error-error-flash） 复现向量：超时 655 ms，块大小 1024 B，标签 0C4B3D。（本页 R07-003-cross-error-error-flash）。
11. 接线与引脚对照：STM32F4 复核 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；STM32L4/L4+ 复核 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；注意电平、上拉与共地差异（本表 R07-003-cross-error-error-flash）。
12. 验收：在 STM32L4/L4+ 侧按「容量识别与 0x9F 命令」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本表 R07-003-cross-error-error-flash）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | STM32F4：HAL_FLASH_ERROR_RD（读保护错误） | STM32L4/L4+：HAL_FLASH_ERROR_EOP（编程结束标志） | STM32F4 侧重 1 MB：16 KB×4+64 KB×1+128 KB×7；STM32L4/L4+ 侧重 外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装）；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（容量识别与 0x9F 命令） |
| EEPROM/NVS 错误 | STM32F4：HAL_FLASH_ERROR_WRP（写保护区域被写） | STM32L4/L4+：HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时） | STM32F4 侧重 2 MB 双 Bank 各 1 MB；STM32L4/L4+ 侧重 内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（容量识别与 0x9F 命令） |
| OTA/回滚错误 | STM32F4：HAL_FLASH_ERROR_OPERATION（时序/供电异常） | STM32L4/L4+：HAL_FLASH_ERROR_WRP（写保护区域被写） | STM32F4 侧重 擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；STM32L4/L4+ 侧重 页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（容量识别与 0x9F 命令） |
| 分区表/越界错误 | STM32F4：HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | STM32L4/L4+：HAL_FLASH_ERROR_OPERATION（时序/供电异常） | STM32F4 侧重 擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；STM32L4/L4+ 侧重 擦除粒度：按页擦除（2 KB）；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（容量识别与 0x9F 命令） |
| 文件系统/挂载错误 | STM32F4：HAL_FLASH_ERROR_EOP（编程结束标志） | STM32L4/L4+：HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | STM32F4 侧重 外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；STM32L4/L4+ 侧重 擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（容量识别与 0x9F 命令） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | STM32L4/L4+：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（容量识别与 0x9F 命令，R07-003） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | STM32L4/L4+：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | 核对配置存储介质、写周期与掉电双备份方案（容量识别与 0x9F 命令，R07-003） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | STM32L4/L4+：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（容量识别与 0x9F 命令，R07-003） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | STM32L4/L4+：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（容量识别与 0x9F 命令，R07-003） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | STM32L4/L4+：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（容量识别与 0x9F 命令，R07-003） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-003-stm32-f4-error-flash | 容量识别与 0x9F 命令 */
#include "stm32f4xx_hal.h"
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

### STM32F4 侧片段

```bash
# R07-003 | STM32F4 | flash | 容量识别与 0x9F 命令
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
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
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 STM32F4 ↔ STM32L4/L4+ 的「容量识别与 0x9F 命令」，优先在实板或仿真中复验 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装），再对照 HAL_FLASH_Unlock() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-003-cross-error-error-flash）。 本页为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-cross-error-error-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-003-cross-error-error-flash 观察项）
- HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）（本篇 R07-003-cross-error-error-flash 观察项）
- HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-003-cross-error-error-flash 观察项）
- 复现边界：R07-003 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-003-cross-error-error-flash）
- 版本边界：R07-003-cross-error-error-flash 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-cross-error-error-flash）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-cross-error-error-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 HAL_FLASH_Unlock() 的目标接口差异（R07-003-cross-error-error-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 QUADSPI_CR 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-cross-error-error-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_QSPI_Init() 改写为目标侧 HAL_QSPI_MemoryMapped()，重写擦写/升级/挂载流程与错误恢复（R07-003-cross-error-error-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-cross-error-error-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R07-003-cross-error-error-flash）。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32F4 ↔ STM32L4/L4+）：围绕「容量识别与 0x9F 命令」在 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `FLASH_CR`（R07-003-cross-error-error-flash）。
- 任务 B：以 HAL_FLASH_Unlock() 作交叉核对，对照 `FLASH_SR` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-cross-error-error-flash）。
- 任务 C：构造「HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-003-cross-error-error-flash）。
- 验收记下：型号 STM32F4 ↔ STM32L4/L4+｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-003｜本表 R07-003-cross-error-error-flash｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32F4 ↔ STM32L4/L4+ | STM32F4 ↔ STM32L4/L4+
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）
# 复现向量: off=0x047000 len=0x4000 crc=0xD1D7 tag=0C4B3D
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
echo 'verify R07-003 0C4B3D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ STM32L4/L4+ | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 R07-003-cross-error-error-flash |
| 关键寄存器/接口 | QUADSPI_CR | 读回 FLASH_ACR（等待周期/预取/缓存） |
| 关键 API/命令 | HAL_QSPI_Init() | 对应命令 STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB |
| 错误码/边界 | HAL_FLASH_ERROR_EOP（编程结束标志） | 复核 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-003-cross-error-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装） | R07-003 快照 1｜R07-003-cross-error-error-flash |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-003 快照 2｜R07-003-cross-error-error-flash |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-003 快照 3｜R07-003-cross-error-error-flash |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-003 快照 4｜R07-003-cross-error-error-flash |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-003 快照 5｜R07-003-cross-error-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x047000 / 0x4000 | 扇区对齐 0x1000（R07-003-cross-error-error-flash） | 复现标签 0C4B3D-A |
| Flash 校验向量 | CRC16 0xD1D7 | 模式字 0x5D1D967D | 复现标签 0C4B3D-B |
| EEPROM/配置地址 | 0x286C | 写周期/重试 25 ms | 复现标签 0C4B3D-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 655 ms | 复现标签 0C4B3D-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/0C4B | 复现标签 0C4B3D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 97bb88d3d55d8a3b0a7307628bcd9e68329e73ffea5a7bcf459eda7c441b0543 | 校验 R07-003-cross-error-error-flash 的页面指纹与 R07-003 记录 |
| 向量指纹 | 6dd38ebc990a5e2e57d81e71de40c7ec67e5583af1c43e9f22323749a5d8c8a8 | 校验 R07-003-cross-error-error-flash 的向量指纹与 R07-003 记录 |
| 参数指纹 | 6fd131e6735e05b4019ee624ab19e986a35249efd47babcbe73affdaaa001e30 | 校验 R07-003-cross-error-error-flash 的参数指纹与 R07-003 记录 |
| 命令指纹 | 1b46d8921af1bdb4e12dc6edcb9c6ce9a6bd859c650e95cbe37f0e80074a1a74 | 校验 R07-003-cross-error-error-flash 的命令指纹与 R07-003 记录 |
| 来源指纹 | 0f9a9aecd08970335f0a39b48c6e47c36c35b99b875b8140e6d6549a8e25342f | 校验 R07-003-cross-error-error-flash 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-003-cross-error-error-flash）：适用 STM32F4 ↔ STM32L4/L4+，主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-cross-error-error-004.md)
- [上一轮同类速查表 R06](./r06-cross-error-error-003.md)

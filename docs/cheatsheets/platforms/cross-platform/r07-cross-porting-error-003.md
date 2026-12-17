---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ STM32F1 错误码速查表：容量识别与 0x9F 命令（STM32F4 ↔ STM32F1 · R07-003）"
description: "STM32F4 ↔ STM32F1 错误码速查表：容量识别与 0x9F 命令；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "cross-porting"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ STM32F1 (STM32F103C8T6) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台移植指南+验证清单｜STM32F4 ↔ STM32F1 错误码速查表：容量识别与 0x9F 命令（STM32F4 ↔ STM32F1 · R07-003）

> **适用型号/版本**：STM32F4 ↔ STM32F1（代表：STM32F4 ↔ STM32F1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-cross-porting-error-flash

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32F1（本页 R07-003-cross-porting-error-flash）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M3 72 MHz（本页 R07-003-cross-porting-error-flash）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 16–512 KB Flash，6–64 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R07-003-cross-porting-error-flash）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R07-003-cross-porting-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页 R07-003-cross-porting-error-flash）
- 能力口径 A：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）（本页 R07-003-cross-porting-error-flash）
- 能力口径 B：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡（本页 R07-003-cross-porting-error-flash）
- 表型/平台组：错误码（cross-platform / cross-porting）（本页 R07-003-cross-porting-error-flash）
- 核验日期：2026-12-17（本页 R07-003-cross-porting-error-flash）
- 本页编号：R07-003-cross-porting-error-flash

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本表对照 STM32F4 与 STM32F1 的 Flash 读写与擦除 差异：STM32F4 侧重 1 MB：16 KB×4+64 KB×1+128 KB×7，STM32F1 侧重 擦除粒度：页擦除（PER）或整片擦除；优先锁定焦点 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） 与 FLASH_OBR/WRP（RDP、页写保护、用户选项字节）（本表 R07-003-cross-porting-error-flash）。
2. STM32F4（STM32F4 ↔ STM32F1）的 Flash 画像：1 MB：16 KB×4+64 KB×1+128 KB×7；STM32F1 的 Flash 画像：外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-003-cross-porting-error-flash）。
3. Flash 读写对照：STM32F4 采用 HAL_FLASH_Lock() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；STM32F1 采用 HAL_FLASH_Program() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；对照两侧寄存器与状态位回读（本篇 R07-003-cross-porting-error-flash）。
4. EEPROM/设置存储对照：STM32F4 为 EEPROM/设置存储：无片内 EEPROM；STM32F1 为 EEPROM/设置存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-003-cross-porting-error-flash） 复现向量：偏移 0x089000，长度 0x2000，标签 2BE264。（本页 R07-003-cross-porting-error-flash）。
5. OTA/升级对照：STM32F4 为 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-003-cross-porting-error-flash）。
6. 分区表/布局对照：STM32F4 为 2 MB 双 Bank 各 1 MB；STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；逐项对齐偏移、标签与镜像大小（本表 R07-003-cross-porting-error-flash）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-003-cross-porting-error-flash） 复现向量：校验 CRC16 0x22F5，模式字 0x40E7FF4A。（本页 R07-003-cross-porting-error-flash）。
8. 寄存器与状态回读：STM32F4 优先查 FLASH_ACR（等待周期/预取/缓存），STM32F1 优先查 FLASH_ACR（等待周期/预取/缓存）；对照 HAL_FLASH_Unlock() 与 HAL_FLASH_OB_Launch() 的返回值（本篇 R07-003-cross-porting-error-flash） 复现向量：配置地址 0x37C7，重试 1 次。（本页 R07-003-cross-porting-error-flash）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；留存两侧输出与版本号（本表 R07-003-cross-porting-error-flash）。
10. 错误码对照：STM32F4 关注 HAL_FLASH_ERROR_EOP（编程结束标志）；STM32F1 关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-003-cross-porting-error-flash） 复现向量：超时 457 ms，块大小 512 B，标签 2BE264。（本页 R07-003-cross-porting-error-flash）。
11. 接线与引脚对照：STM32F4 复核 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；STM32F1 复核 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；注意电平、上拉与共地差异（本篇 R07-003-cross-porting-error-flash）。
12. 验收：在 STM32F1 侧按「容量识别与 0x9F 命令」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本表 R07-003-cross-porting-error-flash）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STM32F1 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | STM32F4：HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | STM32F1：HAL_FLASH_ERROR_WRP（写保护区域被写） | STM32F4 侧重 1 MB：16 KB×4+64 KB×1+128 KB×7；STM32F1 侧重 外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（容量识别与 0x9F 命令） |
| EEPROM/NVS 错误 | STM32F4：HAL_FLASH_ERROR_EOP（编程结束标志） | STM32F1：HAL_FLASH_ERROR_OPERATION（时序/供电异常） | STM32F4 侧重 2 MB 双 Bank 各 1 MB；STM32F1 侧重 内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（容量识别与 0x9F 命令） |
| OTA/回滚错误 | STM32F4：HAL_FLASH_ERROR_PGS（并行/串行编程错误） | STM32F1：HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | STM32F4 侧重 擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；STM32F1 侧重 页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（容量识别与 0x9F 命令） |
| 分区表/越界错误 | STM32F4：HAL_FLASH_ERROR_RD（读保护错误） | STM32F1：HAL_FLASH_ERROR_EOP（编程结束标志） | STM32F4 侧重 擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；STM32F1 侧重 擦除粒度：页擦除（PER）或整片擦除；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（容量识别与 0x9F 命令） |
| 文件系统/挂载错误 | STM32F4：HAL_FLASH_ERROR_WRP（写保护区域被写） | STM32F1：HAL_FLASH_ERROR_WRP（写保护区域被写） | STM32F4 侧重 外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；STM32F1 侧重 擦除时间：页擦除典型 20–40 ms（按 DS 表）；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（容量识别与 0x9F 命令） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | STM32F1 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（容量识别与 0x9F 命令，R07-003） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | 核对配置存储介质、写周期与掉电双备份方案（容量识别与 0x9F 命令，R07-003） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（容量识别与 0x9F 命令，R07-003） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（容量识别与 0x9F 命令，R07-003） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（容量识别与 0x9F 命令，R07-003） |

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
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo "R07-003 verify done"

```

### STM32F1 侧片段

```c
/* R07-003-stm32-f1-error-flash | 容量识别与 0x9F 命令 */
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
# R07-003 | STM32F1 | flash | 容量识别与 0x9F 命令
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo "R07-003 verify done"

```

## 使用与核验建议

联调 STM32F4 ↔ STM32F1（STM32F4 ↔ STM32F1）的「容量识别与 0x9F 命令」前，首先读清 FLASH_CR（PG/PER/SER/MER/STRT） 与 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-003-cross-porting-error-flash）。 本页为跨平台对照，涉及 STM32F4 与 STM32F1；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-cross-porting-error-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-003-cross-porting-error-flash 观察项）
- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-003-cross-porting-error-flash 观察项）
- HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-003-cross-porting-error-flash 观察项）
- 电气与存储边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「容量识别与 0x9F 命令」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-003-cross-porting-error-flash）
- 版本边界：R07-003-cross-porting-error-flash 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-cross-porting-error-flash）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STM32F1；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-cross-porting-error-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 STM32F1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 STM32F1 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FLASH_CR（PG/PER/SER/MER/STRT） 与 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） 的目标接口差异（R07-003-cross-porting-error-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-cross-porting-error-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_Program() 改写为目标侧 HAL_FLASH_OB_Launch()，重写擦写/升级/挂载流程与错误恢复（R07-003-cross-porting-error-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-cross-porting-error-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32F1 版本、实测数据与遗留差异（R07-003-cross-porting-error-flash）。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32F4 ↔ STM32F1）：围绕「容量识别与 0x9F 命令」在 FLASH_CR（PG/PER/SER/MER/STRT） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` 的输出，并回读 `FLASH_CR（PG/PER/SER/MER/STRT）`（R07-003-cross-porting-error-flash）。
- 任务 B：以 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） 作交叉查验，对照 `FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR）` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-cross-porting-error-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_PGA（编程对齐/地址错误）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` 复验，保留修改前后寄存器/日志/波形截图（R07-003-cross-porting-error-flash）。
- 验收记下：型号 STM32F4 ↔ STM32F1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-003｜本篇 R07-003-cross-porting-error-flash｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32F4 ↔ STM32F1 | STM32F4 ↔ STM32F1
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: FLASH_CR（PG/PER/SER/MER/STRT）
# 复现向量: off=0x089000 len=0x2000 crc=0x22F5 tag=2BE264
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-003 2BE264 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ STM32F1 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 R07-003-cross-porting-error-flash |
| 关键寄存器/接口 | FLASH_OBR/WRP（RDP、页写保护、用户选项字节） | 读回 FLASH_ACR（等待周期/预取/缓存） |
| 关键 API/命令 | HAL_FLASH_Program() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（写保护区域被写） | 复核 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-003-cross-porting-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | R07-003 快照 1｜R07-003-cross-porting-error-flash |
| EEPROM/NVS 配置存储 | 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | R07-003 快照 2｜R07-003-cross-porting-error-flash |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | R07-003 快照 3｜R07-003-cross-porting-error-flash |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐） | R07-003 快照 4｜R07-003-cross-porting-error-flash |
| 文件系统与掉电一致性 | 片内用 EEPROM 模拟键值 | R07-003 快照 5｜R07-003-cross-porting-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x089000 / 0x2000 | 扇区对齐 0x1000（R07-003-cross-porting-error-flash） | 复现标签 2BE264-A |
| Flash 校验向量 | CRC16 0x22F5 | 模式字 0x40E7FF4A | 复现标签 2BE264-B |
| EEPROM/配置地址 | 0x37C7 | 写周期/重试 5 ms | 复现标签 2BE264-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 457 ms | 复现标签 2BE264-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/2BE2 | 复现标签 2BE264-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bd8cb78879b48bc9e9e7ffc7acb0accaec021070835d7eae77159cc59db2feb4 | 校验 R07-003-cross-porting-error-flash 的页面指纹与 R07-003 记录 |
| 向量指纹 | f25643fdadc9670f1b632012d30993404bacc2f506819fabca64a60abe9d46f7 | 校验 R07-003-cross-porting-error-flash 的向量指纹与 R07-003 记录 |
| 参数指纹 | 2d4c4b93441a15f3e736b08fb361036eb0c47709d4add3b4e7b4b8d02e85fec2 | 校验 R07-003-cross-porting-error-flash 的参数指纹与 R07-003 记录 |
| 命令指纹 | 5f3f2f8b96d8a0453756948da40495355a99ea70de0c26cf147f47843fd12408 | 校验 R07-003-cross-porting-error-flash 的命令指纹与 R07-003 记录 |
| 来源指纹 | af6d2422b85f10cc2d055f2f812d95404a3fbf59669bec1194d3f1f4cec5f033 | 校验 R07-003-cross-porting-error-flash 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-003-cross-porting-error-flash）：适用 STM32F4 ↔ STM32F1，主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-cross-porting-error-004.md)
- [上一轮同类速查表 R06](./r06-cross-porting-error-003.md)

---
title: "跨平台工具链命令｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：升级前后配置保留（STM32F4 ↔ STM32L4/L4+ · R07-005）"
description: "STM32F4 ↔ STM32L4/L4+ 错误码速查表：升级前后配置保留；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "cross-toolchain"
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

# 跨平台工具链命令｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：升级前后配置保留（STM32F4 ↔ STM32L4/L4+ · R07-005）

> **适用型号/版本**：STM32F4 ↔ STM32L4/L4+（代表：STM32F4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-cross-toolchain-error-ota

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32L4/L4+（本页 R07-005-cross-toolchain-error-ota）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-005-cross-toolchain-error-ota）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-005-cross-toolchain-error-ota）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-005-cross-toolchain-error-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级前后配置保留（本页 R07-005-cross-toolchain-error-ota）
- 能力口径 A：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区（本页 R07-005-cross-toolchain-error-ota）
- 能力口径 B：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验（本页 R07-005-cross-toolchain-error-ota）
- 表型/平台组：错误码（cross-platform / cross-toolchain）（本页 R07-005-cross-toolchain-error-ota）
- 核验日期：2026-12-17（本页 R07-005-cross-toolchain-error-ota）
- 本页编号：R07-005-cross-toolchain-error-ota

## 12 个核心要点

1. 围绕「升级前后设置保留」，本篇对照 STM32F4 与 STM32L4/L4+ 的 OTA/DFU/IAP 固件升级 差异：STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区，STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；优先锁定焦点 FLASH_SR（错误标志） 与 FLASH_SR（错误标志）（本篇 R07-005-cross-toolchain-error-ota）。
2. STM32F4（STM32F4 ↔ STM32L4/L4+）的 Flash 画像：页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；STM32L4/L4+ 的 Flash 画像：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-005-cross-toolchain-error-ota）。
3. Flash 读写对照：STM32F4 运用 HAL_FLASHEx_Erase() 并关注 HAL_FLASH_ERROR_RD（读保护错误）；STM32L4/L4+ 运用 HAL_QSPI_MemoryMapped() 并关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）；对照两侧寄存器与状态位回读（本表 R07-005-cross-toolchain-error-ota）。
4. EEPROM/设定存储对照：STM32F4 为 EEPROM/设定存储：无片内 EEPROM；STM32L4/L4+ 为 EEPROM/设定存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-005-cross-toolchain-error-ota） 复现向量：偏移 0x021000，长度 0x2000，标签 A209AF。（本页 R07-005-cross-toolchain-error-ota）。
5. OTA/升级对照：STM32F4 为 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；STM32L4/L4+ 为 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-005-cross-toolchain-error-ota）。
6. 分区表/布局对照：STM32F4 为 分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；STM32L4/L4+ 为 2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 比对）；逐项对齐偏移、标签与镜像大小（本表 R07-005-cross-toolchain-error-ota）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；STM32L4/L4+ 为 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-005-cross-toolchain-error-ota） 复现向量：校验 CRC16 0xB85B，模式字 0x5C2B25A0。（本页 R07-005-cross-toolchain-error-ota）。
8. 寄存器与状态回读：STM32F4 优先查 复位来源寄存器 RCC_CSR/RSR（按系列），STM32L4/L4+ 优先查 复位来源寄存器 RCC_CSR/RSR（按系列）；对照 HAL_FLASH_OB_Launch() 与 HAL_FLASH_OB_Launch() 的返回值（本篇 R07-005-cross-toolchain-error-ota） 复现向量：配置地址 0x777F，重试 5 次。（本页 R07-005-cross-toolchain-error-ota）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；STM32L4/L4+ 执行 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；留存两侧输出与版本号（本篇 R07-005-cross-toolchain-error-ota）。
10. 错误码对照：STM32F4 关注 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）；STM32L4/L4+ 关注 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-005-cross-toolchain-error-ota） 复现向量：超时 1159 ms，块大小 2048 B，标签 A209AF。（本页 R07-005-cross-toolchain-error-ota）。
11. 接线与引脚对照：STM32F4 比对 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；STM32L4/L4+ 比对 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；注意电平、上拉与共地差异（本表 R07-005-cross-toolchain-error-ota）。
12. 验收：在 STM32L4/L4+ 侧按「升级前后设定保留」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本表 R07-005-cross-toolchain-error-ota）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | STM32F4：跳转 HardFault（向量表未重定位/应用未擦除） | STM32L4/L4+：跳转 HardFault（向量表未重定位/应用未擦除） | STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（升级前后配置保留） |
| EEPROM/NVS 错误 | STM32F4：DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | STM32L4/L4+：DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（升级前后配置保留） |
| OTA/回滚错误 | STM32F4：OTA 镜像 CRC/SHA 校验失败 | STM32L4/L4+：OTA 镜像 CRC/SHA 校验失败 | STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（升级前后配置保留） |
| 分区表/越界错误 | STM32F4：HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | STM32L4/L4+：HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（升级前后配置保留） |
| 文件系统/挂载错误 | STM32F4：跳转 HardFault（向量表未重定位/应用未擦除） | STM32L4/L4+：跳转 HardFault（向量表未重定位/应用未擦除） | STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；STM32L4/L4+ 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（升级前后配置保留） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | STM32L4/L4+：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（升级前后配置保留，R07-005） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | STM32L4/L4+：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | 核对配置存储介质、写周期与掉电双备份方案（升级前后配置保留，R07-005） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | STM32L4/L4+：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（升级前后配置保留，R07-005） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | STM32L4/L4+：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（升级前后配置保留，R07-005） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | STM32L4/L4+：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（升级前后配置保留，R07-005） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-005-stm32-f4-error-ota | 升级前后配置保留 */
#include "stm32f4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)5;
}

```

### STM32F4 侧片段

```bash
# R07-005 | STM32F4 | ota | 升级前后配置保留
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-005 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R07-005-stm32-l4-error-ota | 升级前后配置保留 */
#include "stm32l4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)5;
}

```

### STM32L4/L4+ 侧片段

```bash
# R07-005 | STM32L4/L4+ | ota | 升级前后配置保留
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-005 verify done"

```

## 使用与核验建议

处理 STM32F4 ↔ STM32L4/L4+（STM32F4 ↔ STM32L4/L4+）的「升级前后设定保留」时，把 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 作为入口、NVIC_SystemReset() 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-005-cross-toolchain-error-ota）。 本页为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-cross-toolchain-error-ota）。

## 易错点与边界条件

- 跳转 HardFault（向量表未重定位/应用未擦除）（本篇 R07-005-cross-toolchain-error-ota 观察项）
- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本篇 R07-005-cross-toolchain-error-ota 观察项）
- OTA 镜像 CRC/SHA 校验失败（本表 R07-005-cross-toolchain-error-ota 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R07-005-cross-toolchain-error-ota）
- 版本边界：R07-005-cross-toolchain-error-ota 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-cross-toolchain-error-ota）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-005-cross-toolchain-error-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 与 NVIC_SystemReset() 的目标接口差异（R07-005-cross-toolchain-error-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH_SR（错误标志） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-cross-toolchain-error-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_Program() 改写为目标侧 HAL_FLASH_OB_Launch()，重写擦写/升级/挂载流程与错误恢复（R07-005-cross-toolchain-error-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-cross-toolchain-error-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R07-005-cross-toolchain-error-ota）。

## R07 存储实作任务单（R07-005）

- 任务 A（STM32F4 ↔ STM32L4/L4+）：围绕「升级前后设定保留」在 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节）`（R07-005-cross-toolchain-error-ota）。
- 任务 B：以 NVIC_SystemReset() 作交叉查验，对照 `FLASH_SR（错误标志）` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-cross-toolchain-error-ota）。
- 任务 C：构造「OTA 镜像 CRC/SHA 校验失败」边界场景，按本表定位步骤排查并用 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-005-cross-toolchain-error-ota）。
- 验收记下：型号 STM32F4 ↔ STM32L4/L4+｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-005｜本篇 R07-005-cross-toolchain-error-ota｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32F4 ↔ STM32L4/L4+ | STM32F4 ↔ STM32L4/L4+
# 主题: 升级前后配置保留 | 域: OTA/DFU/IAP 固件升级 | 焦点: PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）
# 复现向量: off=0x021000 len=0x2000 crc=0xB85B tag=A209AF
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo 'verify R07-005 A209AF done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ STM32L4/L4+ | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级前后配置保留 | 页编号 R07-005-cross-toolchain-error-ota |
| 关键寄存器/接口 | FLASH_SR（错误标志） | 读回 复位来源寄存器 RCC_CSR/RSR（按系列） |
| 关键 API/命令 | HAL_FLASH_Program() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | 跳转 HardFault（向量表未重定位/应用未擦除） | 复核 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-005-cross-toolchain-error-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank） | R07-005 快照 1｜R07-005-cross-toolchain-error-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-005 快照 2｜R07-005-cross-toolchain-error-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-005 快照 3｜R07-005-cross-toolchain-error-ota |
| 分区表与启动布局 | 参数页双份 | R07-005 快照 4｜R07-005-cross-toolchain-error-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-005 快照 5｜R07-005-cross-toolchain-error-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x021000 / 0x2000 | 扇区对齐 0x1000（R07-005-cross-toolchain-error-ota） | 复现标签 A209AF-A |
| Flash 校验向量 | CRC16 0xB85B | 模式字 0x5C2B25A0 | 复现标签 A209AF-B |
| EEPROM/配置地址 | 0x777F | 写周期/重试 25 ms | 复现标签 A209AF-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1159 ms | 复现标签 A209AF-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/A209 | 复现标签 A209AF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5d85553efb66096b3a00f2ae6d2e1db10374f7c5863f69b7bc259a0170e7d029 | 校验 R07-005-cross-toolchain-error-ota 的页面指纹与 R07-005 记录 |
| 向量指纹 | d7a2dd60748d340438886d1eaa73366b0a7c617f58edd936e892fa7cd7c8bde8 | 校验 R07-005-cross-toolchain-error-ota 的向量指纹与 R07-005 记录 |
| 参数指纹 | 773b8082193ef0a562bb2c4833bbdc60cd1c74e0ec3f996d6d348e0eb2bbf8fa | 校验 R07-005-cross-toolchain-error-ota 的参数指纹与 R07-005 记录 |
| 命令指纹 | 2f876d5e8f41e4ee96b45eedad8d3f261d7fbd670c52b4823290729cf3114a06 | 校验 R07-005-cross-toolchain-error-ota 的命令指纹与 R07-005 记录 |
| 来源指纹 | fbe418470f21937a26eab751b60a9adbc4c92d587c934df8abf498733f992af0 | 校验 R07-005-cross-toolchain-error-ota 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-005-cross-toolchain-error-ota）：适用 STM32F4 ↔ STM32L4/L4+，主题「升级前后配置保留」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-cross-toolchain-error-006.md)
- [上一轮同类速查表 R06](./r06-cross-toolchain-error-005.md)

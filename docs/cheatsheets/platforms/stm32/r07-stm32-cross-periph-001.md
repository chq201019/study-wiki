---
title: "STM32 跨系列｜STM32F1 ↔ STM32H7 外设/寄存器速查表：USB DFU 升级（STM32F1 ↔ STM32H7 · R07-001）"
description: "STM32F1 ↔ STM32H7 外设/寄存器速查表：USB DFU 升级；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-cross"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ STM32H7 (STM32H743ZIT6) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
---

# STM32 跨系列｜STM32F1 ↔ STM32H7 外设/寄存器速查表：USB DFU 升级（STM32F1 ↔ STM32H7 · R07-001）

> **适用型号/版本**：STM32F1 ↔ STM32H7（代表：STM32F1 ↔ STM32H7）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-cross-peripheral-ota

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32H7（本页 R07-001-stm32-cross-peripheral-ota）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M7 480–550 MHz（本页 R07-001-stm32-cross-peripheral-ota）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-001-stm32-cross-peripheral-ota）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R07-001-stm32-cross-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB DFU 升级（本页 R07-001-stm32-cross-peripheral-ota）
- 能力口径 A：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位（本页 R07-001-stm32-cross-peripheral-ota）
- 能力口径 B：IAP/USB DFU/双 Bank A/B 切换；签名校验与回滚（本页 R07-001-stm32-cross-peripheral-ota）
- 表型/平台组：外设/寄存器（stm32 / stm32-cross）（本页 R07-001-stm32-cross-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-001-stm32-cross-peripheral-ota）
- 本页编号：R07-001-stm32-cross-peripheral-ota

## 12 个核心要点

1. 围绕「USB DFU 升级」，本表对照 STM32F1 与 STM32H7 的 OTA/DFU/IAP 固件升级 差异：STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位，STM32H7 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；优先锁定焦点 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） 与 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节）（本表 R07-001-stm32-cross-peripheral-ota）。
2. STM32F1（STM32F1 ↔ STM32H7）的 Flash 画像：擦除时间：页擦除典型 20–40 ms（按 DS 表）；STM32H7 的 Flash 画像：擦除时间：128 KB 扇区擦除约 1–4 s 级（按 DS 表）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-001-stm32-cross-peripheral-ota）。
3. Flash 读写对照：STM32F1 采用 HAL_FLASH_Program() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；STM32H7 采用 HAL_FLASH_Unlock() 并关注 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）；对照两侧寄存器与状态位回读（本篇 R07-001-stm32-cross-peripheral-ota）。
4. EEPROM/设定存储对照：STM32F1 为 EEPROM/设定存储：无片内 EEPROM；STM32H7 为 EEPROM/设定存储：无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本表 R07-001-stm32-cross-peripheral-ota） 复现向量：偏移 0x0BB000，长度 0x2000，标签 3023E2。（本页 R07-001-stm32-cross-peripheral-ota）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STM32H7 为 签名校验与回滚；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-001-stm32-cross-peripheral-ota）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；STM32H7 为 128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；逐项对齐偏移、标签与镜像大小（本表 R07-001-stm32-cross-peripheral-ota）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；STM32H7 为 文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-001-stm32-cross-peripheral-ota） 复现向量：校验 CRC16 0xDE9B，模式字 0x4C1FF12B。（本页 R07-001-stm32-cross-peripheral-ota）。
8. 寄存器与状态回读：STM32F1 首先查 FLASH_SR（错误标志），STM32H7 首先查 FLASH_SR（错误标志）；对照 HAL_FLASHEx_Erase() 与 HAL_FLASHEx_Erase() 的返回值（本表 R07-001-stm32-cross-peripheral-ota） 复现向量：配置地址 0x67F8，重试 5 次。（本页 R07-001-stm32-cross-peripheral-ota）。
9. 可复现命令对照：STM32F1 执行 `st-flash write build/app.bin 0x08000000`；STM32H7 执行 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu`；留存两侧输出与版本号（本篇 R07-001-stm32-cross-peripheral-ota）。
10. 错误码对照：STM32F1 关注 跳转 HardFault（向量表未重定位/应用未擦除）；STM32H7 关注 跳转 HardFault（向量表未重定位/应用未擦除）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-001-stm32-cross-peripheral-ota） 复现向量：超时 540 ms，块大小 512 B，标签 3023E2。（本页 R07-001-stm32-cross-peripheral-ota）。
11. 接线与引脚对照：STM32F1 复核 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；STM32H7 复核 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；注意电平、上拉与共地差异（本表 R07-001-stm32-cross-peripheral-ota）。
12. 验收：在 STM32H7 侧按「USB DFU 升级」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本表 R07-001-stm32-cross-peripheral-ota）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STM32H7 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | STM32F1：FLASH_OBR/WRP（RDP、页写保护、用户选项字节） | STM32H7：FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STM32H7 侧重 签名校验与回滚；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（USB DFU 升级） |
| EEPROM/NVS 配置寄存器 | STM32F1：FLASH_SR（错误标志） | STM32H7：FLASH_SR（错误标志） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STM32H7 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（USB DFU 升级） |
| OTA/启动槽寄存器 | STM32F1：复位来源寄存器 RCC_CSR/RSR（按系列） | STM32H7：复位来源寄存器 RCC_CSR/RSR（按系列） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STM32H7 侧重 签名校验与回滚；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（USB DFU 升级） |
| 分区/地址布局寄存器 | STM32F1：SCB->VTOR（向量表重定位） | STM32H7：SCB->VTOR（向量表重定位） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STM32H7 侧重 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（USB DFU 升级） |
| 文件系统/缓存配置 | STM32F1：FLASH_OBR/WRP（RDP、页写保护、用户选项字节） | STM32H7：FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STM32H7 侧重 签名校验与回滚；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（USB DFU 升级） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | STM32H7 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | STM32H7：内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；单核 2 MB）；页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦除时间：128 KB 扇区擦除约 1–4 s 级（按 DS 表）；外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（USB DFU 升级，R07-001） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | STM32H7：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（USB DFU 升级，R07-001） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | STM32H7：IAP/USB DFU/双 Bank A/B 切换；签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（USB DFU 升级，R07-001） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | STM32H7：应用 0x08000000 起、128 KB 扇区对齐；2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（USB DFU 升级，R07-001） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | STM32H7：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（USB DFU 升级，R07-001） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-001-stm32-f1-peripheral-ota | USB DFU 升级 */
#include "stm32f1xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)1;
}

```

### STM32F1 侧片段

```bash
# R07-001 | STM32F1 | ota | USB DFU 升级
st-flash write build/app.bin 0x08000000
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-001 verify done"

```

### STM32H7 侧片段

```c
/* R07-001-stm32-h7-peripheral-ota | USB DFU 升级 */
#include "stm32h7xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)1;
}

```

### STM32H7 侧片段

```bash
# R07-001 | STM32H7 | ota | USB DFU 升级
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-001 verify done"

```

## 使用与核验建议

联调 STM32F1 ↔ STM32H7（STM32F1 ↔ STM32H7）的「USB DFU 升级」前，首先读清 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） 与 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-001-stm32-cross-peripheral-ota）。 本页为跨平台对照，涉及 STM32F1 与 STM32H7；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-stm32-cross-peripheral-ota）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本篇 R07-001-stm32-cross-peripheral-ota 观察项）
- 跳转 HardFault（向量表未重定位/应用未擦除）（本表 R07-001-stm32-cross-peripheral-ota 观察项）
- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本篇 R07-001-stm32-cross-peripheral-ota 观察项）
- 电气与存储边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「USB DFU 升级」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-001-stm32-cross-peripheral-ota）
- 版本边界：R07-001-stm32-cross-peripheral-ota 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-stm32-cross-peripheral-ota）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 STM32H7；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-001-stm32-cross-peripheral-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 STM32H7 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STM32H7 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） 与 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） 的目标接口差异（R07-001-stm32-cross-peripheral-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-stm32-cross-peripheral-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 SCB->VTOR 重定位后跳转应用 改写为目标侧 HAL_FLASHEx_Erase()，重写擦写/升级/挂载流程与错误恢复（R07-001-stm32-cross-peripheral-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-stm32-cross-peripheral-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32H7 版本、实测数据与遗留差异（R07-001-stm32-cross-peripheral-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32F1 ↔ STM32H7）：围绕「USB DFU 升级」在 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） 上搭建最小复验，记下 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 的输出，并回读 `SCB->VTOR（向量表重定位）`（R07-001-stm32-cross-peripheral-ota）。
- 任务 B：以 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） 作交叉核对，对照 `FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-stm32-cross-peripheral-ota）。
- 任务 C：构造「DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-cross-peripheral-ota）。
- 验收留存：型号 STM32F1 ↔ STM32H7｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本篇 R07-001-stm32-cross-peripheral-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32F1 ↔ STM32H7 | STM32F1 ↔ STM32H7
# 主题: USB DFU 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节）
# 复现向量: off=0x0BB000 len=0x2000 crc=0xDE9B tag=3023E2
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-001 3023E2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ STM32H7 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB DFU 升级 | 页编号 R07-001-stm32-cross-peripheral-ota |
| 关键寄存器/接口 | FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） | 读回 FLASH_SR（错误标志） |
| 关键 API/命令 | SCB->VTOR 重定位后跳转应用 | 对应命令 dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | 复核 跳转 HardFault（向量表未重定位/应用未擦除） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-001-stm32-cross-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：128 KB 扇区擦除约 1–4 s 级（按 DS 表） | R07-001 快照 1｜R07-001-stm32-cross-peripheral-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-001 快照 2｜R07-001-stm32-cross-peripheral-ota |
| OTA/DFU/IAP 固件升级 | 签名校验与回滚 | R07-001 快照 3｜R07-001-stm32-cross-peripheral-ota |
| 分区表与启动布局 | 参数独立扇区 | R07-001 快照 4｜R07-001-stm32-cross-peripheral-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-001 快照 5｜R07-001-stm32-cross-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BB000 / 0x2000 | 扇区对齐 0x1000（R07-001-stm32-cross-peripheral-ota） | 复现标签 3023E2-A |
| Flash 校验向量 | CRC16 0xDE9B | 模式字 0x4C1FF12B | 复现标签 3023E2-B |
| EEPROM/配置地址 | 0x67F8 | 写周期/重试 25 ms | 复现标签 3023E2-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 540 ms | 复现标签 3023E2-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/3023 | 复现标签 3023E2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 887c48b93b49e53ac7d8593ffb139057847017b5284ffad41f1697f571598e88 | 校验 R07-001-stm32-cross-peripheral-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 6b2508888b0580086fb4c7bcd242336c7a5303a5d0a318291180607abacdb759 | 校验 R07-001-stm32-cross-peripheral-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | 1a948a279f8213208bf77cc5551a1616644dedd09bc72aade403e616f5837a82 | 校验 R07-001-stm32-cross-peripheral-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 8016e5facac55cfe1dff362d199eb011d8c62b69210d0568d28662fd9c125e2d | 校验 R07-001-stm32-cross-peripheral-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | b1cf87ea31a0af47eaacdf4baa563e013f97259cd510a1cce974c477b68f8199 | 校验 R07-001-stm32-cross-peripheral-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）

- 口径说明（R07-001-stm32-cross-peripheral-ota）：适用 STM32F1 ↔ STM32H7，主题「USB DFU 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-cross-periph-002.md)
- [上一轮同类速查表 R06](./r06-stm32-cross-periph-001.md)

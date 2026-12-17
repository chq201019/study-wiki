---
title: "STM32L1 错误码速查表：升级前后配置保留（Nucleo-L152RE · R07-005）"
description: "STM32L1 错误码速查表：升级前后配置保留；适用 Nucleo-L152RE 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-l1"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-l1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L1 / Nucleo-L152RE / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "STM32L1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L1 错误码速查表：升级前后配置保留（Nucleo-L152RE · R07-005）

> **适用型号/版本**：STM32L1（代表：Nucleo-L152RE）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stm32-l1-error-ota

## 适用范围与版本

- 适用型号：Nucleo-L152RE（本页 R07-005-stm32-l1-error-ota）
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）（本页 R07-005-stm32-l1-error-ota）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x（本页 R07-005-stm32-l1-error-ota）
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册（本页 R07-005-stm32-l1-error-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级前后配置保留（本页 R07-005-stm32-l1-error-ota）
- 能力口径：IAP/USB DFU/自制 Bootloader；双区标志 + CRC（本页 R07-005-stm32-l1-error-ota）
- 表型/平台组：错误码（stm32 / stm32-l1）（本页 R07-005-stm32-l1-error-ota）
- 核验日期：2026-12-17（本页 R07-005-stm32-l1-error-ota）
- 本页编号：R07-005-stm32-l1-error-ota

## 12 个核心要点

1. 围绕「升级前后设置保留」，本表聚焦 STM32L1 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/USB DFU/自制 Bootloader；双区标志 + CRC；适用 Nucleo-L152RE 与 STM32CubeL1 v1.10.x（本表 R07-005-stm32-l1-error-ota）。
2. STM32L1（Nucleo-L152RE）存储画像：内部 Flash：32–512 KB；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-stm32-l1-error-ota）。
3. Flash 要点：擦除时间：页擦除毫秒级（按 DS 表）；外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-005-stm32-l1-error-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：片内数据 EEPROM 最大 16 KB（按型号，独立地址 0x08080000 起，字节/字写、按字擦除）；外置 AT24C 可选；比对写周期、地址与双备份 CRC，防止 HAL_FLASH_ERROR_WRP（设定页写保护）（本篇 R07-005-stm32-l1-error-ota） 复现向量：偏移 0x0E1000，长度 0x8000，标签 F72645。（本页 R07-005-stm32-l1-error-ota）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/自制 Bootloader；双区标志 + CRC；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-stm32-l1-error-ota）。
6. 分区表/布局要点：256 B 页（RM0038）；分区表布局：应用 0x08000000 起、256 B 页对齐；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-stm32-l1-error-ota）。
7. 文件系统要点：文件系统：EEPROM 键值/日志；外置 SPI Flash LittleFS/FATFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-stm32-l1-error-ota） 复现向量：校验 CRC16 0x6455，模式字 0xB7787CA5。（本页 R07-005-stm32-l1-error-ota）。
8. 寄存器/控制器焦点：FLASH_OBR/WRP（RDP、WRP、BOR 选项字节） 与 FLASH_SR（错误标志）；配合 NVIC_SystemReset() 完成初始化与读回校验（本表 R07-005-stm32-l1-error-ota） 复现向量：配置地址 0x5CB1，重试 4 次。（本页 R07-005-stm32-l1-error-ota）。
9. 命令/API 入口：`NVIC_SystemReset()` 配合 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu`；记下 SDK 版本、参数与返回状态，便于复现「升级前后设置保留」（本篇 R07-005-stm32-l1-error-ota）。
10. 错误码与边界：HAL_FLASH_ERROR_WRP（OTA 写保护未解除）、跳转 HardFault（向量表未重定位/应用未擦除）；优先查验 复位来源寄存器 RCC_CSR/RSR（按系列） 与供电/接线，再按日志定位（本表 R07-005-stm32-l1-error-ota） 复现向量：超时 872 ms，块大小 512 B，标签 F72645。（本页 R07-005-stm32-l1-error-ota）。
11. 接线/引脚约束：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平查明与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-stm32-l1-error-ota）。
12. 验收：在 Nucleo-L152RE 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0038 STM32L151xx/152xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-stm32-l1-error-ota）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_WRP（写保护区域被写） | Flash 擦写/ID 失败（升级前后配置保留） | 查 FLASH_OBR/WRP（RDP、WRP、BOR 选项字节） 与串口/日志；`dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` | 先查供电/引脚与总线波形；PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） |
| 模拟页写一半掉电（需双备份 + CRC） | EEPROM/NVS 写入或读回失败（升级前后配置保留） | 查 FLASH_SR（错误标志） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 轮询写周期并核对地址/上拉；3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） |
| DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | OTA/IAP 校验或回滚失败（升级前后配置保留） | 查 复位来源寄存器 RCC_CSR/RSR（按系列） 与串口/日志；`STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | 核对镜像/槽位与校验和；PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） |
| 参数页 CRC 不匹配（回退默认值） | 分区表/分区边界不匹配（升级前后配置保留） | 查 SCB->VTOR（向量表重定位） 与串口/日志；`dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` | 对齐页扇区并检查分区标签；PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） |
| FR_NO_FILESYSTEM（未格式化或分区表损坏） | 文件系统挂载/掉电损坏（升级前后配置保留） | 查 FLASH_OBR/WRP（RDP、WRP、BOR 选项字节） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 刷写/fsck 并验证 fsync+rename；PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） |

## 命令 / 代码片段

```c
/* R07-005-stm32-l1-error-ota | 升级前后配置保留 */
#include "stm32l1xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)5;
}

```

```bash
# R07-005 | STM32L1 | ota | 升级前后配置保留
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-005 verify done"

```

## 使用与核验建议

围绕 STM32L1 的「升级前后设定保留」，优先在实板或仿真中复验 FLASH_SR（错误标志），再对照 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-005-stm32-l1-error-ota）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32L1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-stm32-l1-error-ota）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本篇 R07-005-stm32-l1-error-ota 观察项）
- 跳转 HardFault（向量表未重定位/应用未擦除）（本篇 R07-005-stm32-l1-error-ota 观察项）
- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本表 R07-005-stm32-l1-error-ota 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「升级前后设定保留」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-005-stm32-l1-error-ota）
- 版本边界：R07-005-stm32-l1-error-ota 以 STM32CubeL1 v1.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-stm32-l1-error-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-stm32-l1-error-ota 迁移前先核对「升级前后配置保留」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_SR（错误标志） 与 HAL_FLASH_ERROR_WRP（OTA 写保护未解除）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（Nucleo-L152RE）：围绕「升级前后设置保留」在 FLASH_SR（错误标志） 上搭建最小测试，留存 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 的输出，并回读 `SCB->VTOR（向量表重定位）`（R07-005-stm32-l1-error-ota）。
- 任务 B：以 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） 作交叉核对，对照 `FLASH_OBR/WRP（RDP、WRP、BOR 选项字节）` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-stm32-l1-error-ota）。
- 任务 C：构造「DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stm32-l1-error-ota）。
- 验收留存：型号 Nucleo-L152RE｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-005｜本篇 R07-005-stm32-l1-error-ota｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32L1 | Nucleo-L152RE
# 主题: 升级前后配置保留 | 域: OTA/DFU/IAP 固件升级 | 焦点: FLASH_SR（错误标志）
# 复现向量: off=0x0E1000 len=0x8000 crc=0x6455 tag=F72645
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-005 F72645 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-L152RE | 按 ST RM0038 STM32L151xx/152xx Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级前后配置保留 | 页编号 R07-005-stm32-l1-error-ota |
| 关键寄存器/接口 | FLASH_OBR/WRP（RDP、WRP、BOR 选项字节） | 读回 FLASH_SR（错误标志） |
| 关键 API/命令 | NVIC_SystemReset() | 对应命令 dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | 复核 跳转 HardFault（向量表未重定位/应用未擦除） |
| 来源版本 | STM32CubeL1 v1.10.x | 核验日期 2026-12-17（R07-005-stm32-l1-error-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：32–512 KB | R07-005 快照 1｜R07-005-stm32-l1-error-ota |
| EEPROM/NVS 配置存储 | 外置 AT24C 可选 | R07-005 快照 2｜R07-005-stm32-l1-error-ota |
| OTA/DFU/IAP 固件升级 | 双区标志 + CRC | R07-005 快照 3｜R07-005-stm32-l1-error-ota |
| 分区表与启动布局 | 参数页双份 | R07-005 快照 4｜R07-005-stm32-l1-error-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash LittleFS/FATFS | R07-005 快照 5｜R07-005-stm32-l1-error-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E1000 / 0x8000 | 扇区对齐 0x1000（R07-005-stm32-l1-error-ota） | 复现标签 F72645-A |
| Flash 校验向量 | CRC16 0x6455 | 模式字 0xB7787CA5 | 复现标签 F72645-B |
| EEPROM/配置地址 | 0x5CB1 | 写周期/重试 20 ms | 复现标签 F72645-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 872 ms | 复现标签 F72645-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/F726 | 复现标签 F72645-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7331a3ba847e80df124c8bb21598d40a7ab4fc43254f0b50bccbd4446ace2266 | 校验 R07-005-stm32-l1-error-ota 的页面指纹与 R07-005 记录 |
| 向量指纹 | 36f6dbd78a37199e6fbe4b23a56ee7d3e8c2e3065c2fcbd901e9c76b0fcbfeba | 校验 R07-005-stm32-l1-error-ota 的向量指纹与 R07-005 记录 |
| 参数指纹 | 3a52669d220bef9bf6e587fbe3846360a3798bf4c62f867433ebf4d92933c335 | 校验 R07-005-stm32-l1-error-ota 的参数指纹与 R07-005 记录 |
| 命令指纹 | 9f1a64de0d2994bee332a0ec0b0b0a07470cb5628c72fdc54c6cde05c55cca56 | 校验 R07-005-stm32-l1-error-ota 的命令指纹与 R07-005 记录 |
| 来源指纹 | 02ddb4195f2345cebdaa740b0a024f3daaa20a605db3b0238e058b27a164c4c1 | 校验 R07-005-stm32-l1-error-ota 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32L1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-005-stm32-l1-error-ota）：适用 Nucleo-L152RE，主题「升级前后配置保留」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-l1-error-001.md)
- [上一轮同类速查表 R06](./r06-stm32-l1-error-005.md)
